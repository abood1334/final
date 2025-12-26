"""
Notification Service for attack alerts

Uses EmailNotifier utility to avoid duplicating email sending logic.
"""
import logging
import asyncio
from typing import Dict, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

# Try to import EmailNotifier
try:
    from src.utils.email_notifier import EmailNotifier
except ImportError:
    try:
        from utils.email_notifier import EmailNotifier
    except ImportError:
        EmailNotifier = None
        logger.warning("EmailNotifier not available, email notifications will be disabled")


class NotificationService:
    """
    Handles email notifications for detected attacks.
    
    Uses EmailNotifier utility to avoid duplicating email sending logic.
    """
    
    def __init__(self, config: Dict):
        self.config = config
        self.enabled = config.get('enabled', False)
        self.email_notifier: Optional[EmailNotifier] = None
        
        if self.enabled and EmailNotifier is not None:
            try:
                # Convert config format to EmailNotifier format
                self.email_notifier = EmailNotifier(
                    smtp_host=config['smtp_host'],
                    smtp_port=config['smtp_port'],
                    username=config.get('username'),
                    password=config.get('password'),
                    from_email=config['from_email'],
                    to_emails=config['to_emails'],
                    use_ssl=config.get('use_ssl', True),
                    use_starttls=not config.get('use_ssl', True),  # If not SSL, use STARTTLS
                    timeout_seconds=config.get('timeout_seconds', 10.0)
                )
                logger.info("✅ NotificationService initialized with EmailNotifier")
            except Exception as e:
                logger.error(f"❌ Failed to initialize EmailNotifier: {e}")
                self.enabled = False
        elif self.enabled and EmailNotifier is None:
            logger.warning("⚠️ EmailNotifier not available, notifications disabled")
            self.enabled = False
    
    async def send_critical_alert(self, attack, metadata: dict):
        """Send critical alert for high-confidence attacks"""
        if not self.enabled or not self.email_notifier:
            return
        
        subject = f"🚨 CRITICAL ATTACK DETECTED - {attack.attack_type.value.upper()}"
        body = self._format_alert_email(attack, metadata, severity="CRITICAL")
        
        await self._send_email(subject, body)
    
    async def send_warning_alert(self, attack, metadata: dict):
        """Send warning for medium-confidence attacks"""
        if not self.enabled or not self.email_notifier:
            return
        
        subject = f"⚠️ Attack Warning - {attack.attack_type.value}"
        body = self._format_alert_email(attack, metadata, severity="WARNING")
        
        await self._send_email(subject, body)
    
    def _format_alert_email(self, attack, metadata: dict, severity: str) -> str:
        """Format email body"""
        return f"""
        <html>
        <body>
        <h2>🛡️ Attack Detection Alert - {severity}</h2>
        
        <h3>Attack Details:</h3>
        <ul>
            <li><strong>ID:</strong> {attack.attack_id}</li>
            <li><strong>Type:</strong> {attack.attack_type.value.upper()}</li>
            <li><strong>Confidence:</strong> {attack.confidence:.2%}</li>
            <li><strong>Anomaly Score:</strong> {attack.anomaly_score:.4f}</li>
            <li><strong>Timestamp:</strong> {attack.timestamp}</li>
        </ul>
        
        <h3>Network Information:</h3>
        <ul>
            <li><strong>Source IP:</strong> {metadata.get('source_ip', 'N/A')}</li>
            <li><strong>Destination IP:</strong> {metadata.get('destination_ip', 'N/A')}</li>
            <li><strong>Protocol:</strong> {metadata.get('protocol', 'N/A')}</li>
            <li><strong>Port:</strong> {metadata.get('port', 'N/A')}</li>
        </ul>
        
        <h3>Blockchain:</h3>
        <p><strong>Transaction Hash:</strong> {attack.blockchain_tx_hash or 'Pending'}</p>
        
        <hr>
        <p><em>This is an automated alert from the Cyber Attack Detection System.</em></p>
        </body>
        </html>
        """
    
    async def _send_email(self, subject: str, body: str):
        """Send email via EmailNotifier (wrapped in async for compatibility)"""
        if not self.email_notifier:
            return
        
        try:
            # Run the sync EmailNotifier.send_email in a thread pool
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                None,
                lambda: self.email_notifier.send_email(subject, body, subtype="html")
            )
            logger.info(f"✅ Email sent: {subject}")
        except Exception as e:
            logger.error(f"❌ Failed to send email: {e}")