"""Email service for sending contact form notifications."""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging
from datetime import datetime

from ..config import config

logger = logging.getLogger(__name__)


def send_contact_form_email(name: str, email: str, message: str) -> bool:
    """
    Send an email notification when a contact form is submitted.

    Parameters
    ----------
    name : str
        Sender's name
    email : str
        Sender's email address
    message : str
        Message content

    Returns
    -------
    bool
        True if email was sent successfully, False otherwise
    """
    smtp_username = config.smtp_username
    smtp_password = config.smtp_password
    from_email = config.smtp_from_email
    to_email = config.smtp_to_email

    if not all([smtp_username, smtp_password, from_email, to_email]):
        logger.error("SMTP configuration incomplete. Check environment variables.")
        return False

    assert smtp_username is not None
    assert smtp_password is not None
    assert from_email is not None
    assert to_email is not None

    smtp_host = config.smtp_host
    smtp_port = config.smtp_port

    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"New contact form: {name}"
        msg["From"] = from_email
        msg["To"] = to_email

        text_body = f"""
New contact form submission

Received: {timestamp}

Name: {name}
Email: {email}

Message:
{message}
"""

        html_body = f"""
<html>
<head></head>
<body>
    <h2>New contact form submission</h2>
    <p><em>Received: {timestamp}</em></p>
    <hr style="border: none; border-top: 1px solid #ddd; margin: 1rem 0;">
    <p><strong>Name:</strong> {name}</p>
    <p><strong>Email:</strong> {email}</p>
    <h3>Message:</h3>
    <p>{message.replace(chr(10), "<br>")}</p>
</body>
</html>
"""

        part1 = MIMEText(text_body, "plain")
        part2 = MIMEText(html_body, "html")
        msg.attach(part1)
        msg.attach(part2)

        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_username, smtp_password)
            server.send_message(msg)

        logger.info(f"Contact form email sent successfully to {to_email}")
        return True

    except smtplib.SMTPAuthenticationError as e:
        logger.error(f"SMTP authentication failed: {e}")
        return False
    except smtplib.SMTPException as e:
        logger.error(f"SMTP error occurred: {e}")
        return False
    except Exception as e:
        logger.error(f"Unexpected error sending email: {e}")
        return False
