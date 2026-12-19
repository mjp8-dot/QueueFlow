
import asyncio
import os
from logging.config import fileConfig

from dotenv import load_dotenv
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context
from sqlmodel import SQLModel

# 1. Load environment variables
load_dotenv()

# 2. Import all models so SQLModel registers their tables
from app.models import (
    appointment_events,
    appointments,
    organization_operating_hours,
    queue_entry,
    resignation_requests,
    services,
    staff_availability_exceptions,
    staff_invitations,
    staff_profiles,
    staff_services,
    staff_working_hours,
    users,
    jti_blacklist
)

# 3. Alembic configuration
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL is missing from .env")

config.set_main_option(
    "sqlalchemy.url",
    database_url.replace("%", "%%"),
)

# 4. SQLModel metadata for automatic autogeneration
target_metadata = SQLModel.metadata


# 5. Shared autogenerate configuration
def get_migration_config():
    return {
        "target_metadata": target_metadata,
        "compare_type": True,
        "compare_server_default": True,
    }


# 6. Offline migrations
def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        **get_migration_config(),
    )

    with context.begin_transaction():
        context.run_migrations()


# 7. Execute migrations using a database connection
def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        **get_migration_config(),
    )

    with context.begin_transaction():
        context.run_migrations()


# 8. Async migration engine
async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


# 9. Online migrations
def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())


# 10. Migration execution
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
