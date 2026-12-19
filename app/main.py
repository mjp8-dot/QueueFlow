from fastapi import FastAPI
from app.services import lifespan
from app.routes.auth.register import auth_router

app = FastAPI(title="QueueFlow", 
        lifespan=lifespan.lifespan
    )


app.include_router(auth_router)

