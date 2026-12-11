import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

DB_SERVER = os.getenv("DB_SERVER")
DB_NAME = os.getenv("DB_NAME")

COMPANY_EMAIL = os.getenv("COMPANY_EMAIL")
CUSTOMER_EMAIL = os.getenv("CUSTOMER_EMAIL")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

IMAP_SERVER = os.getenv("IMAP_SERVER")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", 465))

BASE_URL = os.getenv("BASE_URL")
SESSION_SECRET = os.getenv("SESSION_SECRET")

AUTO_REPLY = os.getenv("AUTO_REPLY", "false").lower() == "true"