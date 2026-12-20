
from fastapi import FastAPI
from contextlib import asynccontextmanager, aclosing
from rich import print

from app.services.create_admin import create_admin
from app.services.sessions import create_db_and_tables, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):

    try:
        print("[bold green]Starting up the application...[/bold green]")

        await create_db_and_tables()

        print("[bold green]Tables created successfully.[/bold green]")

        # Obtain an actual AsyncSession from the dependency generator
        async with aclosing(get_session()) as session_generator:
            session = await anext(session_generator)
            await create_admin(session)

        yield

        print("[bold green]Shutting down the application...[/bold green]")

    except Exception as e:
        print(f"[bold red]Application error: {e}[/bold red]")
        raise
