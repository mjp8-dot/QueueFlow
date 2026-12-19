
from fastapi import APIRouter, Depends, HTTPException
from fastapi.concurrency import run_in_threadpool
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from app.models.schemas.auth import UserRegister, UserRead
from app.services.sessions import get_session
from app.models.users import User
from passlib.context import CryptContext
from rich import print

auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


@auth_router.post(
    "/register",
    response_model=UserRead,
    status_code=201
)
async def register_user(
    user: UserRegister,
    session: AsyncSession = Depends(get_session)
):

    # Check if the email already exists
    existing_user = await session.scalar(
        select(User).where(User.email == user.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # Hash the password without blocking the event loop
    hashed_password = pwd_context.hash(user.password)

    # Create a new user instance
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hashed_password
    )

    session.add(new_user)

    try:
        await session.commit()
        await session.refresh(new_user)
        print(f"[green]User registered successfully: {new_user.email}[/green]")


    except IntegrityError:
        await session.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return {
        "id": new_user.id,
        "full_name": new_user.full_name,
        "email": new_user.email,
        "role": new_user.role,
        "is_active": new_user.is_active,
        "created_at": new_user.created_at   
    }
