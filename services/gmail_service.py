import smtplib
import ssl

from email.message import EmailMessage

from config import (
    COMPANY_EMAIL,
    CUSTOMER_EMAIL,
    GMAIL_APP_PASSWORD
)


def send_email(recipient, subject, html_reply, plain_reply):

    # Send only to our test customer
    if recipient.lower() != CUSTOMER_EMAIL.lower():
        raise ValueError("Invalid recipient")

    msg = EmailMessage()

    msg["From"] = COMPANY_EMAIL
    msg["To"] = recipient
    msg["Subject"] = subject

    msg.set_content(plain_reply)
    msg.add_alternative(html_reply, subtype="html")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=ssl.create_default_context()
    ) as server:

        server.login(
            COMPANY_EMAIL,
            GMAIL_APP_PASSWORD
        )

        server.send_message(msg)