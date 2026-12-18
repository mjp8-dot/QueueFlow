from fastapi import FastAPI
from contextlib import asynccontextmanager
from rich import print

from app.services.sessions import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):

    try : 

        # Startup code
        print("[bold green]Starting up the application...[/bold green]")

        await create_db_and_tables()

        print("[bold green]Tables created successfully.[/bold green]")

        yield

        print("[bold green]Shutting down the application...[/bold green]")

    except Exception as e:
        print(f"[bold red]Error during application startup: {e}[/bold red]")
        raise e