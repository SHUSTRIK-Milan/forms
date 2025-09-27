from sqlmodel import create_engine

from src.config import database_url

engine = create_engine(database_url) # Подключаемся к БД