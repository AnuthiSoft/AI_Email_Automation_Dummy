from sqlalchemy import (
    Column, Integer, String, Unicode,
    UnicodeText, DateTime, Boolean
)

from database import Base


class EmailRecord(Base):

    __tablename__ = "email_records"

  
    id = Column(Integer, primary_key=True, autoincrement=True)

    conversation_id = Column(String(100))
    message_id = Column(String(255), unique=True)

    user_id = Column(String(50), unique=True)
    customer_name = Column(Unicode(100))
    sender = Column(String(255), unique=True)
    recipient = Column(String(255))

  
    subject = Column(Unicode(500))
    body = Column(UnicodeText)
    received_at = Column(DateTime)

  
    reply = Column(UnicodeText, nullable=True)
    replied_at = Column(DateTime, nullable=True)
    status = Column(String(30), default="received")


    password_hash = Column(String(255), nullable=True)
    reset_token_hash = Column(String(64), nullable=True)
    token_expiry = Column(DateTime, nullable=True)
    token_used = Column(Boolean, default=False)