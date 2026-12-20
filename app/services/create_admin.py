
import os
from fastapi import Depends

from dotenv import load_dotenv
from fastapi.concurrency import run_in_threadpool
from rich import print
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from app.services.sessions import get_session

from app.models.users import User
from app.models.enums import Role


load_dotenv()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


async def create_admin(session: AsyncSession = Depends(get_session)):

    admin_email = os.getenv("admin_username")
    admin_fullname = os.getenv("admin_fullname")
    admin_password = os.getenv("admin_password")

    # Validate environment variables
    if not all([admin_email, admin_fullname, admin_password]):
        raise ValueError("Admin environment variables are missing.")


    # Hash password without blocking the event loop
    hashed_password = pwd_context.hash(admin_password)

    admin = User(
        full_name=admin_fullname,
        email=admin_email,
        hashed_password=hashed_password,
        role=Role.ADMIN
    )

    try:
        session.add(admin)

        await session.commit()
        await session.refresh(admin)

        print(
            f"[green]Admin created successfully: {admin.email}[/green]"
        )

    except Exception as e:
        await session.rollback()

        print(f"[red]Error creating admin: {e}[/red]")
        raise

import os

from dotenv import load_dotenv
from fastapi.concurrency import run_in_threadpool
from rich import print
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext

from app.models.users import User
from app.models.enums import Role


load_dotenv()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


async def create_admin(session: AsyncSession):

    admin_email = os.getenv("admin_username")
    admin_fullname = os.getenv("admin_fullname")
    admin_password = os.getenv("admin_password")

    if not all([admin_email, admin_fullname, admin_password]):
        raise ValueError("Admin environment variables are missing.")

    try:
        # Check if admin already exists
        result = await session.execute(
            select(User).where(User.email == admin_email)
        )

        existing_user = result.scalar_one_or_none()

        if existing_user:
            if existing_user.role == Role.ADMIN:
                print("[yellow]Admin already exists.[/yellow]")
                return

            raise ValueError(
                "This email already belongs to a non-admin user."
            )

        # Hash password
        hashed_password = await run_in_threadpool(
            pwd_context.hash,
            admin_password
        )

        # Create admin
        admin = User(
            full_name=admin_fullname,
            email=admin_email,
            hashed_password=hashed_password,
            role=Role.ADMIN
        )

        session.add(admin)

        await session.commit()
        await session.refresh(admin)

        print(
            f"[green]Admin created successfully: {admin.email}[/green]"
        )

    except Exception:
        await session.rollback()
        raise
