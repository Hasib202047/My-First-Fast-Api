from fastapi import FastAPI
from pydantic import BaseModel

from controller.routes import router
from database import Base, engine

app = FastAPI()

app.include_router(router)
Base.metadata.create_all(bind=engine)
@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

class User(BaseModel):
    username: str
    password: str
@app.post("/user")
async def create_user(user: User):
    return {"username is": user.username, "password is ": user.password}
