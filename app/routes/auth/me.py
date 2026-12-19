from fastapi import APIRouter, Depends, HTTPException
from app.dependency.Bearer import oauth2_scheme
from app.services.get_user_data import get_current_user
from typing import Annotated

me_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@me_router.get("/me")
async def get_current_user(
    current_user = Depends(get_current_user)
):

    if not current_user:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    return current_user


    