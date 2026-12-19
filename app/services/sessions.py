from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from dotenv import load_dotenv
import os

from sqlmodel import SQLModel  

from app.models import appointment_events, appointments, organization_operating_hours, queue_entry, resignation_requests, services, staff_availability_exceptions, staff_invitations, staff_profiles, staff_services, staff_working_hours, users, jti_blacklist

load_dotenv()  # Load environment variables from .env file

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL is not set in the environment variables.")

engine = create_async_engine(database_url, echo=False)

Session = async_sessionmaker(bind = engine, expire_on_commit=False, class_=AsyncSession) 

async def create_db_and_tables():

    async with engine.begin() as connection:

        await connection.run_sync(
            SQLModel.metadata.create_all
        )
    

async def get_session():
    async with Session() as session:
        yield session