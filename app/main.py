from fastapi import FastAPI
from app.services import lifespan

app = FastAPI(lifespan=lifespan.lifespan)

