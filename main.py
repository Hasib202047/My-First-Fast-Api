from fastapi import FastAPI
from pydantic import BaseModel

from controller.routes import router
from database import Base, engine

app = FastAPI()

app.include_router(router)
Base.metadata.create_all(bind=engine)

