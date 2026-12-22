
from itsdangerous import (
    URLSafeTimedSerializer,
    BadSignature,
    SignatureExpired
)
from dotenv import load_dotenv
import os

load_dotenv()

urlsafe_token_secret_key = os.getenv("urlsafe_token_secret_key")
base_url = os.getenv("BASE_URL")

if not urlsafe_token_secret_key:
    raise RuntimeError("Invitation token secret key is missing")

if not base_url:
    raise RuntimeError("BASE_URL is missing")

serializer = URLSafeTimedSerializer(
    secret_key=urlsafe_token_secret_key,
    salt="invitation-token"
)


def generate_invitation_link(email: str):

    token = serializer.dumps({"email": email})

    invitation_link = f"{base_url}/admin/staff-invite/verify?token={token}"
    
    return invitation_link


def decode_invitation_token(token: str, max_age: int = 86400):

    try:
        data = serializer.loads(token, max_age=max_age)
        return data

    except SignatureExpired as e:
        raise ValueError("Invitation token has expired") from e

    except BadSignature as e:
        raise ValueError("Invalid invitation token") from e
