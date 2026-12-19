
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from app.services.get_token_data import get_token_data
from app.services.sessions import get_session
from app.models.jti_blacklist import JtiBlacklist


logout_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@logout_router.post("/logout")
async def logout(
    token_data: dict = Depends(get_token_data),
    session: AsyncSession = Depends(get_session)
):
    # Extract JTI from decoded JWT
    jti = token_data.get("jti")

    if not jti:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    # Check whether token is already blacklisted
    existing_entry = await session.get(JtiBlacklist, jti)

    if existing_entry:
        return {
            "message": "User already logged out"
        }

    # Add token JTI to blacklist
    new_blacklist_entry = JtiBlacklist(jti=jti)

    try:
        session.add(new_blacklist_entry)
        await session.commit()

        return {
            "message": "User logged out successfully"
        }

    except Exception:
        await session.rollback()

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
