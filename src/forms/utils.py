from datetime import timedelta, datetime, timezone
from passlib.context import CryptContext

import jwt

from ..config import secret_key, algorithm

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto") # Создаем контекст шифрования паролей, используя argon2

def verify_password(plain_password, hashed_password): # Функция верификации пароля
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password): # Хэширование пароля
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta | None = None): # Создаем bearer токен
    to_encode = data.copy() # Копируем dict, чтобы не изменять исходный
    if expires_delta: # Вычисляем время жизни токена
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire}) # Устанавливаем время жизни токена
    encoded_jwt = jwt.encode(to_encode, secret_key, algorithm=algorithm) # Кодируем данные в jwt
    return encoded_jwt