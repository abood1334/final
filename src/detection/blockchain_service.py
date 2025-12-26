"""
Blockchain Service for Attack Detection System
Handles blockchain operations for recording attacks and verification (without IPFS)
"""

import json
import hashlib
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
from web3 import Web3
# إزالة geth_poa_middleware - لا نحتاجه للشبكات المحلية
import logging
from dataclasses import asdict
import os

logger = logging.getLogger(__name__)

class BlockchainService:
    """
    خدمة البلوك تشين - تتعامل مع جميع عمليات البلوك تشين (بدون IPFS)
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        تهيئة خدمة البلوك تشين
        
        Args:
            config: إعدادات البلوك تشين
        """
        self.config = config
        self.web3 = None
        self.contract = None
        self.account = None
        
        # تهيئة البلوك تشين
        self._initialize_blockchain()
        
        logger.info("✅ BlockchainService initialized successfully (without IPFS)")
    
    def _initialize_blockchain(self):
        """تهيئة اتصال البلوك تشين"""
        try:
            # تهيئة Web3
            self.web3 = Web3(Web3.HTTPProvider(self.config['rpc_url']))
            
            # إزالة middleware للشبكات الخاصة - لا نحتاجه للشبكات المحلية
            # if self.config.get('network') == 'private':
            #     self.web3.middleware_onion.inject(geth_poa_middleware, layer=0)
            
            # التحقق من الاتصال
            if not self.web3.is_connected():
                raise ConnectionError("Failed to connect to blockchain network")
            
            # تحميل العقد الذكي
            contract_address = self.config['contract_address']
            # تحويل العنوان إلى checksum address
            contract_address = self.web3.to_checksum_address(contract_address)
            contract_abi = self._load_contract_abi()
            
            self.contract = self.web3.eth.contract(
                address=contract_address,
                abi=contract_abi
            )
            
            # تهيئة الحساب
            private_key = self.config['private_key']
            self.account = self.web3.eth.account.from_key(private_key)
            
            logger.info(f"🔗 Connected to blockchain: {self.config['network']}")
            logger.info(f"📄 Contract address: {contract_address}")
            logger.info(f"👤 Account address: {self.account.address}")
            
        except Exception as e:
            logger.error(f"❌ Failed to initialize blockchain: {e}")
            raise
    
    def _load_contract_abi(self) -> List[Dict]:
        """تحميل ABI للعقد الذكي"""
        try:
            from src.utils.common import resolve_path_from_config
            
            abi_path = self.config['contract_abi']
            
            # Resolve path using shared utility
            abi_path_resolved = resolve_path_from_config(abi_path, fallback_to_cwd=True)
            abi_path = str(abi_path_resolved)
            
            logger.info(f"🔍 Final ABI path: {abi_path}")
            logger.info(f"🔍 File exists: {os.path.exists(abi_path)}")
            
            with open(abi_path, 'r') as f:
                abi_data = json.load(f)
                
            # إذا كان الملف يحتوي على ABI داخل كائن، استخرجه
            if 'abi' in abi_data:
                return abi_data['abi']
            else:
                return abi_data
                
        except Exception as e:
            logger.error(f"❌ Failed to load contract ABI: {e}")
            # ABI افتراضي للعقد الذكي
            return self._get_default_contract_abi()
    
    def _get_default_contract_abi(self) -> List[Dict]:
        """ABI افتراضي للعقد الذكي (بدون IPFS)"""
        return [
            {
                "inputs": [
                    {"internalType": "uint256", "name": "_timestamp", "type": "uint256"},
                    {"internalType": "string", "name": "_attackType", "type": "string"},
                    {"internalType": "uint256", "name": "_confidence", "type": "uint256"},
                    {"internalType": "string", "name": "_sourceIp", "type": "string"},
                    {"internalType": "string", "name": "_targetIp", "type": "string"}
                ],
                "name": "recordAttack",
                "outputs": [{"internalType": "bytes32", "name": "", "type": "bytes32"}],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            {
                "inputs": [{"internalType": "bytes32", "name": "_attackId", "type": "bytes32"}],
                "name": "verifyAttack",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            {
                "anonymous": False,
                "inputs": [
                    {"indexed": True, "internalType": "bytes32", "name": "attackId", "type": "bytes32"},
                    {"indexed": False, "internalType": "string", "name": "attackType", "type": "string"},
                    {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"},
                    {"indexed": False, "internalType": "uint256", "name": "confidence", "type": "uint256"}
                ],
                "name": "AttackRecorded",
                "type": "event"
            }
        ]
    
    def record_attack(self, attack_record) -> Dict[str, str]:
        """
        تسجيل الهجوم في البلوك تشين (بدون IPFS)
        
        Args:
            attack_record: سجل الهجوم
            
        Returns:
            Dict: معلومات المعاملة
        """
        try:
            # تسجيل في البلوك تشين مباشرة
            tx_hash = self._record_on_blockchain(attack_record)
            
            result = {
                'transaction_hash': tx_hash,
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'block_number': self._get_transaction_block(tx_hash),
                'attack_id': attack_record.attack_id,
                'attack_type': attack_record.attack_type.value,
                'confidence': attack_record.confidence
            }
            
            logger.info(f"📝 Attack recorded to blockchain: {attack_record.attack_id}")
            return result
            
        except Exception as e:
            logger.error(f"❌ Failed to record attack to blockchain: {e}")
            raise
    
    def _record_on_blockchain(self, attack_record) -> str:
        """تسجيل الهجوم في البلوك تشين (بدون IPFS)"""
        try:
            # تحضير المعاملات
            timestamp = int(datetime.now(timezone.utc).timestamp())
            attack_type = attack_record.attack_type.value
            confidence = int(attack_record.confidence * 1000)  # تحويل إلى integer
            source_ip = getattr(attack_record, 'source_ip', '0.0.0.0')
            target_ip = getattr(attack_record, 'target_ip', '0.0.0.0')
            
            # إنشاء المعاملة
            transaction = self.contract.functions.recordAttack(
                timestamp,
                attack_type,
                confidence,
                source_ip,
                target_ip
            ).build_transaction({
                'from': self.account.address,
                'gas': self.config.get('gas_limit', 500000),
                'gasPrice': self.config.get('gas_price', 20000000000),
                'nonce': self.web3.eth.get_transaction_count(self.account.address)
            })
            
            # توقيع المعاملة
            signed_txn = self.web3.eth.account.sign_transaction(transaction, self.account.key)
            
            # إرسال المعاملة
            tx_hash = self.web3.eth.send_raw_transaction(signed_txn.raw_transaction)
            
            # انتظار تأكيد المعاملة
            receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash)
            
            logger.info(f"✅ Transaction confirmed: {tx_hash.hex()}")
            return tx_hash.hex()
            
        except Exception as e:
            logger.error(f"❌ Failed to record on blockchain: {e}")
            raise
    
    def _get_transaction_block(self, tx_hash: str) -> int:
        """الحصول على رقم البلوك للمعاملة"""
        try:
            receipt = self.web3.eth.get_transaction_receipt(tx_hash)
            return receipt['blockNumber']
        except Exception as e:
            logger.warning(f"⚠️ Could not get block number for transaction: {e}")
            return 0
    
    def verify_attack(self, attack_id: str, validator_id: str) -> bool:
        """
        التحقق من صحة هجوم في البلوك تشين
        
        Args:
            attack_id: معرف الهجوم
            validator_id: معرف المحقق
            
        Returns:
            bool: نجح التحقق أم لا
        """
        try:
            # تحويل attack_id إلى bytes32
            attack_id_bytes = self._string_to_bytes32(attack_id)
            
            # إنشاء المعاملة
            transaction = self.contract.functions.verifyAttack(attack_id_bytes).build_transaction({
                'from': self.account.address,
                'gas': self.config.get('gas_limit', 200000),
                'gasPrice': self.config.get('gas_price', 20000000000),
                'nonce': self.web3.eth.get_transaction_count(self.account.address)
            })
            
            # توقيع المعاملة
            signed_txn = self.web3.eth.account.sign_transaction(transaction, self.account.key)
            
            # إرسال المعاملة
            tx_hash = self.web3.eth.send_raw_transaction(signed_txn.raw_transaction)
            
            # انتظار تأكيد المعاملة
            receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash)
            
            logger.info(f"✅ Attack verified: {attack_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to verify attack: {e}")
            return False
    
    def get_attack_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """
        الحصول على تاريخ الهجمات من البلوك تشين
        
        Args:
            limit: عدد السجلات المطلوبة
            
        Returns:
            List[Dict]: قائمة بسجلات الهجمات
        """
        try:
            # الحصول على أحدث الأحداث
            events = self.contract.events.AttackRecorded.get_logs(from_block=0)
            
            # ترتيب الأحداث حسب البلوك
            events.sort(key=lambda x: x['blockNumber'], reverse=True)
            
            # أخذ العدد المطلوب
            recent_events = events[:limit]
            
            # تحويل الأحداث إلى بيانات قابلة للقراءة
            attack_history = []
            for event in recent_events:
                attack_data = {
                    'attack_id': event['args']['attackId'].hex(),
                    'attack_type': event['args']['attackType'],
                    'timestamp': event['args']['timestamp'],
                    'confidence': event['args']['confidence'] / 1000.0,  # تحويل إلى float
                    'block_number': event['blockNumber'],
                    'transaction_hash': event['transactionHash'].hex()
                }
                attack_history.append(attack_data)
            
            logger.info(f"📊 Retrieved {len(attack_history)} attack records")
            return attack_history
            
        except Exception as e:
            logger.error(f"❌ Failed to get attack history: {e}")
            return []
    
    def get_attack_details(self, attack_id: str) -> Optional[Dict[str, Any]]:
        """
        الحصول على تفاصيل هجوم محدد
        
        Args:
            attack_id: معرف الهجوم
            
        Returns:
            Dict: تفاصيل الهجوم أو None
        """
        try:
            # تحويل attack_id إلى bytes32
            attack_id_bytes = self._string_to_bytes32(attack_id)
            
            # استدعاء دالة العقد الذكي
            attack_data = self.contract.functions.attacks(attack_id_bytes).call()
            
            if attack_data[0] == 0:  # لم يتم العثور على الهجوم
                return None
            
            # تحويل البيانات
            details = {
                'attack_id': attack_id,
                'timestamp': attack_data[0],
                'attack_type': attack_data[1],
                'confidence': attack_data[2] / 1000.0,  # تحويل إلى float
                'source_ip': attack_data[3],
                'target_ip': attack_data[4],
                'validator': attack_data[5],
                'verified': attack_data[6]
            }
            
            return details
            
        except Exception as e:
            logger.error(f"❌ Failed to get attack details: {e}")
            return None
    
    def _string_to_bytes32(self, text: str) -> bytes:
        """تحويل نص إلى bytes32"""
        # قطع النص إلى 32 بايت
        text_bytes = text.encode('utf-8')[:32]
        # إضافة padding
        return text_bytes.ljust(32, b'\x00')
    
    def get_network_info(self) -> Dict[str, Any]:
        """الحصول على معلومات الشبكة"""
        try:
            return {
                'network_id': self.web3.eth.chain_id,
                'latest_block': self.web3.eth.block_number,
                'gas_price': self.web3.eth.gas_price,
                'account_balance': self.web3.eth.get_balance(self.account.address),
                'is_connected': self.web3.is_connected()
            }
        except Exception as e:
            logger.error(f"❌ Failed to get network info: {e}")
            return {}
    
    def get_attack_statistics(self) -> Dict[str, Any]:
        """
        إحصائيات الهجمات من البلوك تشين
        
        Returns:
            Dict: إحصائيات مختلفة
        """
        try:
            # الحصول على جميع الأحداث
            events = self.contract.events.AttackRecorded.get_logs(from_block=0)
            
            if not events:
                return {'total_attacks': 0}
            
            # تحليل الإحصائيات
            attack_types = {}
            hourly_counts = {}
            confidence_levels = []
            
            for event in events:
                # نوع الهجوم
                attack_type = event['args']['attackType']
                attack_types[attack_type] = attack_types.get(attack_type, 0) + 1
                
                # التوقيت (بالساعة)
                timestamp = event['args']['timestamp']
                hour = datetime.fromtimestamp(timestamp, tz=timezone.utc).strftime('%Y-%m-%d %H:00')
                hourly_counts[hour] = hourly_counts.get(hour, 0) + 1
                
                # مستوى الثقة
                confidence = event['args']['confidence'] / 1000.0
                confidence_levels.append(confidence)
            
            # حساب الإحصائيات
            stats = {
                'total_attacks': len(events),
                'attack_types': attack_types,
                'most_common_attack': max(attack_types, key=attack_types.get) if attack_types else None,
                'hourly_distribution': hourly_counts,
                'average_confidence': sum(confidence_levels) / len(confidence_levels) if confidence_levels else 0,
                'max_confidence': max(confidence_levels) if confidence_levels else 0,
                'min_confidence': min(confidence_levels) if confidence_levels else 0
            }
            
            logger.info(f"📈 Generated statistics for {len(events)} attacks")
            return stats
            
        except Exception as e:
            logger.error(f"❌ Failed to get attack statistics: {e}")
            return {'error': str(e)}
    
    def close(self):
        """إغلاق الاتصالات"""
        try:
            logger.info("🔌 Blockchain connections closed")
        except Exception as e:
            logger.error(f"❌ Error closing connections: {e}")




