"""
SMTP Email Notifier Utility

Provides a simple, typed interface to send alert emails via SMTP with TLS/SSL.
"""

from __future__ import annotations

import logging
import smtplib
import ssl
from email.message import EmailMessage
from typing import Iterable, List, Optional


logger = logging.getLogger(__name__)


class EmailNotifier:
    """SMTP email notifier.

    This class encapsulates the logic for sending emails through an SMTP server
    using TLS or SSL. It is designed to be reusable and safe to call from
    detection/alerting code paths.

    Args:
        smtp_host: SMTP server hostname.
        smtp_port: SMTP server port. Commonly 465 for SSL, 587 for STARTTLS.
        username: SMTP username (if authentication is required).
        password: SMTP password (if authentication is required).
        from_email: Sender email address that appears in the email.
        to_emails: Iterable of recipient email addresses.
        use_ssl: Whether to use implicit SSL (smtplib.SMTP_SSL). Defaults to False.
        use_starttls: Whether to upgrade to TLS via STARTTLS. Defaults to True.
        timeout_seconds: Socket timeout for SMTP operations.

    Raises:
        ValueError: If configuration is invalid.
    """

    def __init__(
        self,
        *,
        smtp_host: str,
        smtp_port: int,
        from_email: str,
        to_emails: Iterable[str],
        username: Optional[str] = None,
        password: Optional[str] = None,
        use_ssl: bool = False,
        use_starttls: bool = True,
        timeout_seconds: Optional[float] = 10.0,
    ) -> None:
        if not smtp_host or not smtp_port:
            raise ValueError("SMTP host and port must be provided")
        if not from_email:
            raise ValueError("from_email must be provided")
        recipients: List[str] = list(to_emails or [])
        if not recipients:
            raise ValueError("to_emails must include at least one recipient")

        self.smtp_host = smtp_host
        self.smtp_port = int(smtp_port)
        self.username = username
        self.password = password
        self.from_email = from_email
        self.to_emails = recipients
        self.use_ssl = use_ssl
        self.use_starttls = use_starttls
        self.timeout_seconds = timeout_seconds

    def send_email(self, subject: str, body: str, *, subtype: str = "plain") -> None:
        """Send an email.

        Args:
            subject: Email subject line.
            body: Email body content.
            subtype: Content subtype for the body, e.g., "plain" or "html".

        Raises:
            smtplib.SMTPException: On SMTP-related failures.
            OSError: On network/socket errors.
        """
        message = EmailMessage()
        message["From"] = self.from_email
        message["To"] = ", ".join(self.to_emails)
        message["Subject"] = subject
        message.set_content(body, subtype=subtype)

        try:
            if self.use_ssl:
                context = ssl.create_default_context()
                with smtplib.SMTP_SSL(
                    self.smtp_host,
                    self.smtp_port,
                    context=context,
                    timeout=self.timeout_seconds,
                ) as server:
                    self._login_if_needed(server)
                    server.send_message(message)
            else:
                with smtplib.SMTP(
                    self.smtp_host,
                    self.smtp_port,
                    timeout=self.timeout_seconds,
                ) as server:
                    if self.use_starttls:
                        context = ssl.create_default_context()
                        server.starttls(context=context)
                    self._login_if_needed(server)
                    server.send_message(message)

            logger.info("📧 Alert email sent successfully to %s", ", ".join(self.to_emails))
        except Exception as exc:  # Allow caller to decide on failure policy
            logger.error("❌ Failed to send alert email: %s", exc)
            raise

    def _login_if_needed(self, server: smtplib.SMTP) -> None:
        """Login to the SMTP server if credentials are provided."""
        if self.username and self.password:
            server.login(self.username, self.password)


def build_email_notifier_from_config(config: dict) -> Optional[EmailNotifier]:
    """Build an EmailNotifier from a nested config dict.

    This function looks under blockchain.alerts for an email configuration.

    Expected schema examples:

    blockchain:
      alerts:
        email_enabled: true  # legacy flag, optional
        email:
          enabled: true
          smtp_host: smtp.example.com
          smtp_port: 587
          username: your_username
          password: your_password
          from_email: alerts@example.com
          to_emails: ["you@example.com"]
          use_ssl: false
          use_starttls: true

    Returns:
        EmailNotifier if enabled and properly configured, otherwise None.
    """
    try:
        blockchain_cfg = (config or {}).get("blockchain", {})
        alerts_cfg = blockchain_cfg.get("alerts", {})

        # Support both legacy and new schema
        legacy_enabled = bool(alerts_cfg.get("email_enabled", False))
        email_cfg = alerts_cfg.get("email", {})
        enabled = bool(email_cfg.get("enabled", legacy_enabled))
        if not enabled:
            return None

        smtp_host = email_cfg.get("smtp_host")
        smtp_port = int(email_cfg.get("smtp_port", 587))
        username = email_cfg.get("username")
        password = email_cfg.get("password")
        from_email = email_cfg.get("from_email")
        to_emails = email_cfg.get("to_emails", [])
        use_ssl = bool(email_cfg.get("use_ssl", False))
        use_starttls = bool(email_cfg.get("use_starttls", True))

        return EmailNotifier(
            smtp_host=smtp_host,
            smtp_port=smtp_port,
            username=username,
            password=password,
            from_email=from_email,
            to_emails=to_emails,
            use_ssl=use_ssl,
            use_starttls=use_starttls,
        )
    except Exception as exc:
        logger.error("❌ Failed to build EmailNotifier from config: %s", exc)
        return None


