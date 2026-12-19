from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.schemas.auth import Token
from app.services.sessions import get_session
from app.models.users import User
from sqlmodel import select
from passlib.context import CryptContext
from app.services.jwt import create_token
from rich import print

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

login_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@login_router.post("/login", response_model=Token)
async def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session)    
):

    username = form_data.username
    password = form_data.password

    # check if the user exists in the database
    user = await session.scalar(
        select(User).where(User.email == username)
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # verify the password
    if not pwd_context.verify(password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # check if the user is active
    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive"
        )
    
    token = await create_token({
        "sub": str(user.id)
    })

    print(f"[green]User logged in successfully: {user.email}[/green]")

    return {
        "access_token": token, 
        "token_type": "bearer"
        }