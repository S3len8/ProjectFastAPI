from typing import Optional
from fastapi import FastAPI, Depends
import uvicorn
from pydantic import BaseModel
from typing_extensions import Annotated
from contextlib import asynccontextmanager

from database import create_tables, delete_tables
from schemas import STaskAdd


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    print("База очищена")
    await create_tables()
    print("База готова")
    yield
    print("Виключення")


app = FastAPI(lifespan=lifespan)

tasks = []

@app.post("/tasks")
async def add_tasks(task: Annotated[STaskAdd, Depends()]):
    tasks.append(task)
    return {"ok": True}


# @app.get("/tasks")
# def get_home():
#     task = Task(name="Запиши це відео")
#     return {"Hello": task}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8888, reload=True)