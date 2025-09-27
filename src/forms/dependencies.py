
from typing import Annotated

import jwt
from fastapi import HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from sqlmodel import Session

from .service import read_user
from src.database import engine
from ..config import secret_key, algorithm

# База данных

def get_session():
    with Session(engine) as session: # Создаем сессию
        yield session

# Авторизация и регистрация

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") # Создаем путь в который клиент стучится, чтобы получить токен

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: Session = Depends(get_session)): # Получаем пользователя по токену, получаемый стучаясь в "/login"
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm]) # Декодируем токен
        user_id = payload.get("sub") # Достаем sub параметр, в который мы ранее закладывали user_id

        if user_id is None:
            raise credentials_exception
    except InvalidTokenError as e:
        raise credentials_exception
    user = await read_user(user_id, session) # Ищем пользователя по user_id
    if user is None:
        raise credentials_exception
    return user