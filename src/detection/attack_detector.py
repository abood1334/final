"""
Attack Detection Layer for IoT Intrusion Detection System
Real-time attack detection with optional blockchain integration
Datasets: NSL-KDD, UNSW-NB15, CICIoT2023
"""

from __future__ import annotations

import asyncio
import logging
import threading
import time
from collections import deque
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from secrets import token_hex
from typing import Any, Dict, List, Optional, Protocol, Sequence, Tuple

import numpy as np
import torch
import yaml

try:
    from detection.notification_service import NotificationService  # type: ignore
except (ImportError, ModuleNotFoundError):
    try:
        from src.detection.notification_service import NotificationService  # type: ignore
    except (ImportError, ModuleNotFoundError):
        NotificationService = None  # type: ignore

from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError

logger = logging.getLogger(__name__)


class AttackType(Enum):
    DOS = "dos"
    NORMAL = "normal"
    OTHER = "other"
    PROBE = "probe"
    R2L = "r2l"
    U2R = "u2r"


class DetectionConfidence(Enum):
    LOW = "low"          # 0.0 - 0.4
    MEDIUM = "medium"    # 0.4 - 0.7
    HIGH = "high"        # 0.7 - 0.9
    CRITICAL = "critical"  # 0.9 - 1.0


class ModelProtocol(Protocol):
    def predict(
        self, network_batch: np.ndarray, *, device: str
    ) -> Tuple[Sequence[int], np.ndarray, Optional[np.ndarray], Optional[np.ndarray]]:
        ...

    def get_anomaly_scores(self, network_batch: np.ndarray, *, device: str) -> np.ndarray:
        ...


@dataclass(slots=True)
class AttackRecord:
    attack_id: str
    timestamp: str

    attack_type: AttackType
    confidence: float
    anomaly_score: float

    # Network context
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    protocol: Optional[str] = None
    port: Optional[int] = None

    # New device identity
    device_name: Optional[str] = None
    mac_address: Optional[str] = None

    # Verification
    verified: bool = False
    validator_id: Optional[str] = None

    # Blockchain
    blockchain_tx_hash: Optional[str] = None
    ipfs_hash: Optional[str] = None


@dataclass(slots=True)
class DetectionConfig:
    anomaly_threshold: float = 0.5
    confidence_threshold: float = 0.7
    blockchain_enabled: bool = True
    auto_verify: bool = False
    alert_on_high_confidence: bool = True
    alert_on_critical: bool = True
    batch_size: int = 32
    max_queue_size: int = 1000
    enable_async_processing: bool = True
    device: str = "cpu"
 


class PerformanceMetrics:
    def __init__(self) -> None:
        self.total_processed = 0
        self.total_detections = 0
        self.avg_processing_time = 0.0
        self.last_processing_time = 0.0
        self._processing_times: deque[float] = deque(maxlen=100)
        self._instant_rates: deque[float] = deque(maxlen=100)
        self._lock = threading.RLock()

    def update(self, processing_time: float, batch_size: int, detections: int) -> None:
        with self._lock:
            self.total_processed += batch_size
            self.total_detections += detections
            self.last_processing_time = processing_time
            self._processing_times.append(processing_time)
            self.avg_processing_time = (
                sum(self._processing_times) / len(self._processing_times)
                if self._processing_times
                else 0.0
            )
            if processing_time > 0:
                self._instant_rates.append(batch_size / processing_time)

    def get_metrics(self) -> Dict[str, Any]:
        with self._lock:
            return {
                "total_processed": self.total_processed,
                "total_detections": self.total_detections,
                "avg_processing_time": self.avg_processing_time,
                "last_processing_time": self.last_processing_time,
                "detection_rate": self.total_detections / max(1, self.total_processed),
                "samples_per_second": (
                    sum(self._instant_rates) / len(self._instant_rates)
                    if self._instant_rates
                    else 0.0
                ),
            }


class AttackDetector:
    def __init__(
        self,
        model: ModelProtocol,
        config: DetectionConfig,
        blockchain_service: Optional[Any] = None,
    ) -> None:
        self.model = model
        self.config = config
        self.blockchain_service = blockchain_service

        self.notification_service = None
        self._alert_executor = ThreadPoolExecutor(max_workers=2, thread_name_prefix="AlertSender")
        self._blockchain_executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="Blockchain")

        self.device = getattr(config, "device", "cpu")

        self.attack_queue: deque[AttackRecord] = deque(maxlen=config.max_queue_size)
        self._attack_index: Dict[str, AttackRecord] = {}
        self._queue_lock = threading.RLock()

        self.detection_stats: Dict[str, Any] = {
            "total_detections": 0,
            "verified_attacks": 0,
            "false_positives": 0,
            "by_type": {attack_type.value: 0 for attack_type in AttackType},
        }

        self.performance_metrics = PerformanceMetrics()
        self.class_names: List[str] = ["dos", "normal", "other", "probe", "r2l", "u2r"]

        self._init_notification_service()
        self._is_running = True

        logger.info("AttackDetector initialized")

    def _init_notification_service(self) -> None:
        try:
            if NotificationService is None:
                logger.info("NotificationService module not available")
                return

            # Use shared utility to find and load config
            from src.utils.common import find_config_file, load_yaml_config
            
            config_file = find_config_file("config.yaml")
            if not config_file:
                logger.warning("Config file not found, notifications disabled")
                return
            
            logger.info("Found config file at: %s", config_file)
            full_cfg = load_yaml_config(str(config_file))

            # استخدام قسم email من config
            notification_cfg = full_cfg.get('email', {})
            if notification_cfg and notification_cfg.get('enabled', False):
                self.notification_service = NotificationService(notification_cfg)
                logger.info("NotificationService initialized")
            else:
                logger.warning("Email notifications disabled or configuration not found")

        except (ImportError, AttributeError, ValueError) as e:
            logger.error("Failed to initialize NotificationService: %s", e, exc_info=True)

    def detect_batch(
        self, network_batch: np.ndarray, metadata_list: Optional[List[Dict[str, Any]]] = None
    ) -> List[AttackRecord]:
        start_time = time.perf_counter()
        detected_attacks: List[AttackRecord] = []

        try:
            if network_batch is None:
                logger.warning("Empty batch received")
                return []

            # Validate array using helper (with try/except to handle validation errors gracefully)
            from src.utils.validation_helpers import validate_array_input
            try:
                validate_array_input(network_batch, min_dim=2, check_empty=True, logger_instance=logger)
            except (ValueError, TypeError):
                logger.warning("Invalid batch shape, skipping")
                return []
            
            if network_batch.ndim != 2 or network_batch.shape[0] == 0:
                logger.warning("Invalid batch shape: %s", getattr(network_batch, "shape", None))
                return []

            if not np.all(np.isfinite(network_batch)):
                logger.warning("Batch contains NaN/Inf values; skipping")
                return []

            n_samples = int(network_batch.shape[0])

            if metadata_list and len(metadata_list) != n_samples:
                logger.warning("Metadata length %d != batch size %d; ignoring metadata", len(metadata_list), n_samples)
                metadata_list = None

            with torch.no_grad():
                # استخدام predict للحصول على التوقعات والاحتمالات
                predictions, probabilities, features, attention_weights = \
                    self.model.predict(
                        network_batch, 
                        device=self.device
                    )
                
                # الحصول على anomaly_scores من دالة get_anomaly_scores
                anomaly_scores = self.model.get_anomaly_scores(
                    network_batch,
                    device=self.device
                )

            # Defensive checks on shapes
            try:
                probs_arr = np.asarray(probabilities)
                preds_arr = np.asarray(predictions, dtype=int)
                anom_arr = np.asarray(anomaly_scores, dtype=float)
            except Exception:
                logger.error("Model outputs are not array-like; aborting batch")
                return []

            if preds_arr.shape[0] != n_samples or anom_arr.shape[0] != n_samples:
                logger.error("Output length mismatch: preds=%s, anomalies=%s, n=%d",
                             preds_arr.shape, anom_arr.shape, n_samples)
                return []

            
            class_names = self.class_names
            conf_thr = float(self.config.confidence_threshold)
            anom_thr = float(self.config.anomaly_threshold)  # Use anomaly threshold from config
            alert_async = bool(self.config.enable_async_processing)
            bc_enabled = bool(self.config.blockchain_enabled and self.blockchain_service)
            
            from src.utils.validation_helpers import (
                safe_get_index,
                safe_convert_to_float
            )
            
            for i in range(n_samples):
                idx = int(preds_arr[i])
                
                # Use helper for bounds checking
                class_name = safe_get_index(class_names, idx, default=None, logger_instance=logger)
                if class_name is None:
                    continue

                # Use helper for safe float conversion
                conf = safe_convert_to_float(
                    probs_arr[i][idx] if idx < len(probs_arr[i]) else None,
                    default=0.0,
                    logger_instance=logger
                )
                
                # Get anomaly score for this sample
                anom_score = safe_convert_to_float(
                    anom_arr[i] if i < len(anom_arr) else None,
                    default=0.0,
                    logger_instance=logger
                )
                
                # Check both confidence and anomaly thresholds
                if conf < conf_thr or anom_score < anom_thr:
                    continue

                try:
                    attack_type = AttackType(class_name)
                except ValueError:
                    logger.warning("Unknown class name for index %d; skipping", idx)
                    continue

                if attack_type == AttackType.NORMAL:
                    continue

                meta = metadata_list[i] if metadata_list else {}
                record = self._create_attack_record(
                    attack_type=attack_type,
                    confidence=conf,
                    anomaly_score=float(anom_arr[i]),
                    metadata=meta,
                )

                detected_attacks.append(record)
                self._add_to_queue(record)

                if bc_enabled:
                    if alert_async:
                        self._submit_blockchain_task(record)
                    else:
                        self._record_to_blockchain(record)

                self._send_alert(record)

            for attack in detected_attacks:
                self._update_stats(attack)

            processing_time = time.perf_counter() - start_time
            self.performance_metrics.update(processing_time, n_samples, len(detected_attacks))
            logger.info("Batch detection: %d attacks in %.3fs", len(detected_attacks), processing_time)
            return detected_attacks

        except Exception as e:
            logger.error("Error in batch detection: %s", e)
            processing_time = time.perf_counter() - start_time
            safe_size = int(getattr(network_batch, "shape", (0,))[0]) if hasattr(network_batch, "shape") else 0
            self.performance_metrics.update(processing_time, safe_size, 0)
            return []

    async def detect_batch_async(
        self, network_batch: np.ndarray, metadata_list: Optional[List[Dict[str, Any]]] = None
    ) -> List[AttackRecord]:
        loop = asyncio.get_running_loop()
        return await loop.run_in_executor(None, self.detect_batch, network_batch, metadata_list)

    def _submit_blockchain_task(self, attack_record: AttackRecord) -> None:
        """
        Submit blockchain recording task asynchronously.
        
        Includes error handling for immediate failures during task submission.
        """
        if not self._is_running:
            return
        try:
            fut = self._blockchain_executor.submit(self._record_to_blockchain, attack_record)
            fut.add_done_callback(lambda f: self._handle_blockchain_result(f, attack_record))
        except Exception as e:
            logger.error(f"Failed to submit blockchain task for {attack_record.attack_id}: {e}", exc_info=True)

    def _handle_blockchain_result(self, future, attack_record: AttackRecord) -> None:
        try:
            result = future.result(timeout=30)
            if result:
                attack_record.blockchain_tx_hash = result.get("transaction_hash")
                attack_record.ipfs_hash = result.get("ipfs_hash")
                logger.info("Attack recorded to blockchain: %s", attack_record.attack_id)
        except FuturesTimeoutError:
            logger.error("Blockchain recording timed out for %s", attack_record.attack_id)
        except Exception as e:
            logger.error("Blockchain recording failed for %s: %s", attack_record.attack_id, e)

    def _create_attack_record(
        self,
        attack_type: AttackType,
        confidence: float,
        anomaly_score: float,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> AttackRecord:
        attack_id = self._generate_attack_id(attack_type, confidence, metadata)
        meta = metadata or {}
        return AttackRecord(
            attack_id=attack_id,
            timestamp=datetime.now(timezone.utc).isoformat(),
            attack_type=attack_type,
            confidence=confidence,
            anomaly_score=anomaly_score,
            source_ip=meta.get("source_ip"),
            destination_ip=meta.get("destination_ip"),
            protocol=meta.get("protocol"),
            port=meta.get("port"),
            device_name=meta.get("device_name"),
            mac_address=meta.get("mac_address"),
            verified=False,
        )


    def _generate_attack_id(
        self, attack_type: AttackType, confidence: float, metadata: Optional[Dict[str, Any]]
    ) -> str:
        return f"ATT_{token_hex(8)}"

    def _add_to_queue(self, attack_record: AttackRecord) -> None:
        with self._queue_lock:
            if len(self.attack_queue) >= self.config.max_queue_size:
                oldest = self.attack_queue.popleft()
                self._attack_index.pop(oldest.attack_id, None)

            self.attack_queue.append(attack_record)
            self._attack_index[attack_record.attack_id] = attack_record

    def _record_to_blockchain(self, attack_record: AttackRecord) -> Optional[Dict[str, str]]:
        try:
            if self.blockchain_service and self._is_running:
                return self.blockchain_service.record_attack(attack_record)
        except Exception as e:
            logger.error("Failed to record to blockchain: %s", e)
        return None

    def _send_alert(self, attack_record: AttackRecord) -> None:
        try:
            if self.notification_service is None or not self._is_running:
                return

            level = self._get_confidence_level(attack_record.confidence)
            metadata = {
                'source_ip': attack_record.source_ip,
                'destination_ip': attack_record.destination_ip,
                'protocol': attack_record.protocol,
                'port': attack_record.port,
            }

            # Fix async usage: Use run_in_executor or call sync methods directly
            # asyncio.run() cannot be used inside an already running event loop
            if self.config.alert_on_critical and level is DetectionConfidence.CRITICAL:
                # Submit async function properly using run_in_executor
                self._alert_executor.submit(
                    self._send_alert_sync,
                    self.notification_service.send_critical_alert,
                    attack_record,
                    metadata
                )
            elif self.config.alert_on_high_confidence and level is DetectionConfidence.HIGH:
                self._alert_executor.submit(
                    self._send_alert_sync,
                    self.notification_service.send_warning_alert,
                    attack_record,
                    metadata
                )
            elif self.config.alert_on_high_confidence and level is DetectionConfidence.MEDIUM:
                # إرسال تنبيه حتى للثقة المتوسطة (≥ 0.4)
                self._alert_executor.submit(
                    self._send_alert_sync,
                    self.notification_service.send_warning_alert,
                    attack_record,
                    metadata
                )
        except Exception as e:
            logger.error(f"Failed to send alert: {e}", exc_info=True)
    
    def _send_alert_sync(self, alert_func, attack_record: AttackRecord, metadata: Dict[str, Any]):
        """
        Helper method to run async alert function in executor.
        
        This creates a new event loop in the executor thread, which is safe
        when called from ThreadPoolExecutor.
        """
        try:
            # Create new event loop for this thread
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                loop.run_until_complete(alert_func(attack_record, metadata))
            finally:
                loop.close()
        except Exception as e:
            logger.error(f"Failed to send alert: {e}", exc_info=True)

        except Exception as e:
            logger.error("Failed to send alert: %s", e)


    @staticmethod
    def _get_confidence_level(confidence: float) -> DetectionConfidence:
        if confidence >= 0.9:
            return DetectionConfidence.CRITICAL
        if confidence >= 0.7:
            return DetectionConfidence.HIGH
        if confidence >= 0.4:
            return DetectionConfidence.MEDIUM
        return DetectionConfidence.LOW

    def _update_stats(self, attack_record: AttackRecord) -> None:
        with self._queue_lock:
            self.detection_stats["total_detections"] += 1
            self.detection_stats["by_type"][attack_record.attack_type.value] += 1
            if attack_record.verified:
                self.detection_stats["verified_attacks"] += 1

    def update_config(self, new_config: DetectionConfig) -> None:
        with self._queue_lock:
            old_config = self.config
            self.config = new_config

            if new_config.max_queue_size != old_config.max_queue_size:
                self.attack_queue = deque(self.attack_queue, maxlen=new_config.max_queue_size)
                self._attack_index = {r.attack_id: r for r in self.attack_queue}

            # refresh cached fields
            self.device = getattr(new_config, "device", "cpu")

            logger.info("Configuration updated")

    def get_detection_stats(self) -> Dict[str, Any]:
        with self._queue_lock:
            # return nested copy so callers cannot mutate internal counters
            return {
                "total_detections": int(self.detection_stats["total_detections"]),
                "verified_attacks": int(self.detection_stats["verified_attacks"]),
                "false_positives": int(self.detection_stats["false_positives"]),
                "by_type": dict(self.detection_stats["by_type"]),
            }

    def get_performance_metrics(self) -> Dict[str, Any]:
        return self.performance_metrics.get_metrics()

    def get_attack_queue(self, limit: Optional[int] = None) -> List[AttackRecord]:
        with self._queue_lock:
            if limit and limit > 0:
                return list(self.attack_queue)[-limit:]
            return list(self.attack_queue)

    def get_attack_by_id(self, attack_id: str) -> Optional[AttackRecord]:
        with self._queue_lock:
            return self._attack_index.get(attack_id)

    def verify_attack(self, attack_id: str, validator_id: str) -> bool:
        with self._queue_lock:
            attack = self._attack_index.get(attack_id)
            if attack is None:
                logger.warning("Attack not found for verification: %s", attack_id)
                return False
            if not attack.verified:
                attack.verified = True
                attack.validator_id = validator_id
                self.detection_stats["verified_attacks"] += 1
            logger.info("Attack verified: %s by %s", attack_id, validator_id)
            return True

    def clear_queue(self) -> None:
        with self._queue_lock:
            self.attack_queue.clear()
            self._attack_index.clear()
            logger.info("Attack queue cleared")

    @contextmanager
    def temporary_config(self, temp_config: DetectionConfig):
        original_config = self.config
        try:
            self.update_config(temp_config)
            yield
        finally:
            self.update_config(original_config)

    def close(self) -> None:
        logger.info("Shutting down AttackDetector...")
        self._is_running = False
        try:
            self._alert_executor.shutdown(wait=True, cancel_futures=True)
        except TypeError:
            self._alert_executor.shutdown(wait=True)
        try:
            self._blockchain_executor.shutdown(wait=True, cancel_futures=True)
        except TypeError:
            self._blockchain_executor.shutdown(wait=True)
        logger.info("AttackDetector shutdown completed")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def __del__(self):
        # Avoid exceptions during interpreter shutdown or partial init
        if getattr(self, "_is_running", False):
            try:
                self.close()
            except Exception:
                pass
