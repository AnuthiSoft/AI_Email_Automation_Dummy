from datetime import datetime, timezone

from jinja2 import Environment, FileSystemLoader, select_autoescape

from database import SessionLocal
from models.email import EmailRecord

from services.gemini_service import (
    classify_email,
    generate_reply
)

from services.auth_service import generate_reset_link
from services.gmail_service import send_email

from config import BASE_DIR, CUSTOMER_EMAIL


templates = Environment(
    loader=FileSystemLoader(BASE_DIR / "templates"),
    autoescape=select_autoescape(["html"])
)


def process_customer_email():

    db = SessionLocal()

    try:

        # 1. Fetch customer query from SQL Server
        record = db.query(EmailRecord).filter_by(
            sender=CUSTOMER_EMAIL
        ).first()

        if not record:
            print("Customer not found")
            return

        if record.status in ("sent", "sending", "send_error"):
            print("Already sent or requires status verification")
            return

        # 2. Identify customer intent using Gemini
        intent = classify_email(
            record.subject,
            record.body
        )

        if intent != "PASSWORD_RESET":
            print("Not a password reset query")
            return

        # 3. Generate actual LLM response
        generated_reply = generate_reply(
            record.subject,
            record.body
        )

        # 4. Generate dummy password reset link
        reset_link = generate_reset_link(record)

        # 5. Format the LLM response as HTML email
        template = templates.get_template(
            "email_reply.html"
        )

        html_reply = template.render(
            customer_name=record.customer_name,
            user_id=record.user_id,
            generated_reply=generated_reply,
            reset_link=reset_link
        )

        plain_reply = (
            f"Hello {record.customer_name},\n\n"
            f"{generated_reply}\n\n"
            f"User ID: {record.user_id}\n\n"
            f"Test reset URL: {reset_link}"
        )

        # 6. Save generated response
        record.reply = generated_reply
        record.status = "sending"

        db.commit()

        # 7. Send actual email to customer
        try:
            send_email(
                recipient=record.sender,
                subject=f"Re: {record.subject}",
                html_reply=html_reply,
                plain_reply=plain_reply
            )
        except Exception:
            record.status = "send_error"
            db.commit()
            raise

        # 8. Update database after successful sending
        record.status = "sent"

        record.replied_at = datetime.now(
            timezone.utc
        ).replace(tzinfo=None)

        db.commit()

        print("Email sent successfully to:", record.sender)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()