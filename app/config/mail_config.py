from pathlib import Path
from dotenv import load_dotenv
import os
from fastapi_mail import ConnectionConfig

BASE_DIR = Path(__file__).resolve().parents[1]

PROJECT_ROOT = BASE_DIR.parent

load_dotenv(PROJECT_ROOT / ".env")

TEMPLATE_DIR = BASE_DIR / "templates"

conf = ConnectionConfig(

    MAIL_USERNAME = os.getenv("MAIL_USERNAME"),

    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),

    MAIL_FROM=os.getenv("MAIL_FROM"),

    MAIL_PORT=int(os.getenv("MAIL_PORT", "587")),


    MAIL_SERVER=os.getenv("MAIL_SERVER","smtp.gmail.com"),

    MAIL_STARTTLS=True,

    MAIL_SSL_TLS=False,

    USE_CREDENTIALS=True,

    VALIDATE_CERTS=True,

    TEMPLATE_FOLDER=TEMPLATE_DIR
)


