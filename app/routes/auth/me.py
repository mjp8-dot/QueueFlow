from fastapi import APIRouter, Depends, HTTPException
from app.dependency.Bearer import oauth2_scheme
from app.services.get_user_data import get_current_user
from typing import Annotated
from app.services.get_token_data import get_token_data
from app.services.sessions import get_session
from app.models.jti_blacklist import JtiBlacklist

me_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@me_router.get("/me")
async def get_current_user(
    current_user = Depends(get_current_user),
    token_data: dict = Depends(get_token_data),
    session = Depends(get_session)
):

    if not token_data:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    jti = token_data.get("jti")

    blacklisted_token = await session.get(JtiBlacklist, jti)

    if blacklisted_token:
        raise HTTPException(
            status_code=401,
            detail="You are not logged in"
        )

    return current_user


    