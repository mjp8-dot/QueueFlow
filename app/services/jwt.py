
from jwt import encode, decode
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from uuid import uuid4

load_dotenv()

jwt_secret_key = os.getenv("JWT_SECRET_KEY")

if not jwt_secret_key:
    raise RuntimeError("JWT_SECRET_KEY is not configured")


async def create_token(
    payload: dict,
    expires_delta: timedelta = timedelta(days=1)
) -> str:

    expire = datetime.now(timezone.utc) + expires_delta

    jti = str(uuid4())

    to_encode = payload.copy()
    to_encode["exp"] = expire
    to_encode["jti"] = jti

    token = encode(
        payload=to_encode,
        key=jwt_secret_key,
        algorithm="HS256"
    )

    return token


async def decode_token(token: str) -> dict:

    try:
        payload = decode(
            jwt=token,
            key=jwt_secret_key,
            algorithms=["HS256"]
        )

        return payload

    except ExpiredSignatureError:
        raise ExpiredSignatureError("Token has expired")

    except InvalidTokenError:
        raise InvalidTokenError("Invalid token")
