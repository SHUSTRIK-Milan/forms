from fastapi import FastAPI
from sqlmodel import SQLModel

from src.forms.router import router as forms_router

from .database import engine

app = FastAPI(
    title="Forms Project",
    version="1.0.0",
    description="Ассинхронное web-приложение. Аналог бэкенда Яндекс Форм"
)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app.include_router(forms_router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {"message": "Hello World!"}