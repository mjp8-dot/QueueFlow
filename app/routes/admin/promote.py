from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated
from uuid import UUID
from app.services.get_user_data import get_current_user
from app.services.sessions import get_session
from sqlmodel import select
from app.models.users import User
from app.models.enums import Role
from passlib.context import CryptContext
from app.models.users import User

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

admin_promote_router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)


@admin_promote_router.post("/users/{user_id}/promote")
async def promote_user_to_admin(
    user_data: Annotated[dict, Depends(get_current_user)],
    user_id: UUID,
    password: str,
    session: AsyncSession = Depends(get_session)
):

    if not user_data or user_data.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="You do not have permission to perform this action"
        )

    new_admin = await session.scalar(
        select(User).where(User.id == user_id)
    )

    if not new_admin:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    current_admin_id = user_data.get("id")

    current_admin_password = await session.scalar(
        select(User.hashed_password).where(
            User.id == current_admin_id
        )
    )

    check_password = pwd_context.verify(
        password,
        current_admin_password
    )

    if not check_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    try:
        new_admin.role = Role.ADMIN

        session.add(new_admin)
        await session.commit()
        await session.refresh(new_admin)

        

        return {
            "message": f"User {new_admin.email} has been promoted to admin."
        }

    except Exception:
        await session.rollback()
        raise HTTPException(
            status_code=500,
            detail="An error occurred while promoting the user"
        )
