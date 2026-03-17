import logging

logger = logging.getLogger(__name__)


def send_email(to_email: str, subject: str, body: str) -> None:
    logger.info("Email to %s | subject=%s | body=%s", to_email, subject, body)
