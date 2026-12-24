import os
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    BackgroundTasks,
    Request,
    Form
)
from fastapi.templating import Jinja2Templates
from itsdangerous import BadSignature, SignatureExpired
from app.services.get_user_data import get_current_user
from app.utils.urlsafeToken.invitation import password_reset_serializer
from app.services.mails.emailhandler import EmailHandler
from app.services.sessions import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.users import User
from passlib.context import CryptContext
from sqlmodel import select


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

change_password_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

templates = Jinja2Templates(directory="app/templates")


# 1. Send password reset email
@change_password_router.post("/forgot-password")
async def forgot_password(
    background_tasks: BackgroundTasks,
    user_data=Depends(get_current_user)
):

    if not user_data:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    base_url = os.getenv("BASE_URL")

    if not base_url:
        raise HTTPException(
            status_code=500,
            detail="BASE_URL is not configured."
        )

    token = password_reset_serializer.dumps({
        "email": user_data.get("email")
    })

    reset_link = (
        f"{base_url}/auth/reset-password?token={token}"
    )

    email_handler = EmailHandler()

    background_tasks.add_task(
        email_handler.send_password_reset_email,
        user_email=user_data.get("email"),
        reset_link=reset_link
    )

    return {
        "message": "Password reset email request processed."
    }


# 2. Verify token and display reset password page
@change_password_router.get("/reset-password")
async def verify_password_reset_token(
    request: Request,
    token: str
):

    try:
        data = password_reset_serializer.loads(
            token,
            max_age=900
        )

        email = data.get("email")

        if not email:
            raise HTTPException(
                status_code=400,
                detail="Invalid token data."
            )

        return templates.TemplateResponse(
            request=request,
            name="reset_password.html",
            context={
                "email": email,
                "token": token
            }
        )

    except SignatureExpired:
        raise HTTPException(
            status_code=400,
            detail="Password reset link has expired."
        )

    except BadSignature:
        raise HTTPException(
            status_code=400,
            detail="Invalid password reset link."
        )


# 3. Receive details and update password
@change_password_router.post("/reset-password")
async def reset_password_submit(
    token: str = Form(...),
    new_password: str = Form(...),
    confirm_password: str = Form(...),
    session: AsyncSession = Depends(get_session)
):

    if new_password != confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match."
        )

    try:
        data = password_reset_serializer.loads(
            token,
            max_age=900
        )

        email = data.get("email")

        if not email:
            raise HTTPException(
                status_code=400,
                detail="Invalid token data."
            )

        user_details = await session.scalar(
            select(User).where(User.email == email)
        )

        if not user_details:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        hashed_password = pwd_context.hash(new_password)

        user_details.hashed_password = hashed_password

        try:
            await session.commit()
            await session.refresh(user_details)

            return {
                "message": "Password has been reset successfully."
            }

        except Exception as e:
            await session.rollback()

            raise HTTPException(
                status_code=500,
                detail="Failed to update password."
            ) from e

    except SignatureExpired:
        raise HTTPException(
            status_code=400,
            detail="Password reset link has expired."
        )

    except BadSignature:
        raise HTTPException(
            status_code=400,
            detail="Invalid password reset link."
        )
