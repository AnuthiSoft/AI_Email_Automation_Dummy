from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL, BASE_DIR

client = genai.Client(api_key=GEMINI_API_KEY)

# Classification prompt
CLASSIFICATION_PROMPT = (
    BASE_DIR / "prompts" / "email_prompt.txt"
).read_text(encoding="utf-8")

# Reply generation prompt
REPLY_PROMPT = (
    BASE_DIR / "prompts" / "reply_prompt.txt"
).read_text(encoding="utf-8")


# Identify customer intent
def classify_email(subject, body):

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=f"Subject: {subject}\nBody: {body}",
        config={
            "system_instruction": CLASSIFICATION_PROMPT,
            "temperature": 0
        }
    )

    result = (response.text or "").strip().upper()

    if result == "PASSWORD_RESET":
        return "PASSWORD_RESET"

    return "OTHER"


# Generate customer email reply
def generate_reply(subject, body):

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=f"Subject: {subject}\nBody: {body}",
        config={
            "system_instruction": REPLY_PROMPT,
            "temperature": 0.3
        }
    )

    reply = (response.text or "").strip()

    if not reply:
        raise ValueError("Gemini returned an empty response")

    return reply