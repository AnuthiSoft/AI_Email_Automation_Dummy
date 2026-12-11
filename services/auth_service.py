import secrets
import hashlib

from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash

from config import BASE_URL

password_hasher = PasswordHash.recommended()


def hash_token(token):

    return hashlib.sha256(token.encode()).hexdigest()



def generate_reset_link(record):

    token = secrets.token_urlsafe(32)

    record.reset_token_hash = hash_token(token)

    record.token_expiry = (
        datetime.now(timezone.utc).replace(tzinfo=None)
        + timedelta(hours=24)
    )
    # links expire in 24 hours.

    record.token_used = False

    reset_link = f"{BASE_URL}/setPassword/{token}"

    return reset_link



def hash_password(password):

    return password_hasher.hash(password)



def verify_password(password, stored_hash):

    if not stored_hash:
        return False

    return password_hasher.verify(password, stored_hash)