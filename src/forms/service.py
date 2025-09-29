from datetime import timedelta

from fastapi import HTTPException, status, Depends
from sqlmodel import Session
from fastapi.security import OAuth2PasswordRequestForm

from . import crud
from . import schemas
from .utils import verify_password, get_password_hash
from .utils import create_access_token
from .models import User
from ..config import access_token_expire_minutes

# Таблица Users

async def create_user(user, session: Session):
    user = await crud.create_user(user, session)

async def read_users(session: Session):
    users = await crud.read_users(session)
    return users

async def read_user(user_id: int, session: Session):
    user = await crud.read_user(user_id, session)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

async def delete_user(user_id: int, session: Session):
    user = await crud.delete_user(user_id, session)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"ok": True}

async def read_me_forms(owner_id: int, session: Session):
    forms = await crud.read_me_forms(owner_id, session)
    return forms

async def read_me_form(owner_id: int, form_id: int, session: Session):
    form = await crud.read_me_form(owner_id, form_id, session)
    return form

# Авторизация и регистрация

async def login(form_data: OAuth2PasswordRequestForm, session: Session):
    user = await crud.read_user_by_email(form_data.username, session)
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=float(access_token_expire_minutes))
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    return access_token

async def register(user: schemas.UserCreate, session: Session):
    db_user = await crud.read_user_by_email(user.email, session)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pw = get_password_hash(user.password)
    user = User(
        name=user.name,
        email=user.email,
        password=hashed_pw
    )

    return await crud.register(user, session)

# Формы

async def create_form(form: schemas.FormCreate, owner_id: int, session: Session):
    new_form = await crud.create_form(form, owner_id, session)
    return {"status": "ok", "form_id": new_form.id}

async def update_form(form_id: int, form: schemas.FormUpdate, owner_id: int, session: Session):
    update_form = await crud.read_me_form(owner_id, form_id, session)
    if not update_form:
        raise HTTPException(404, "Form not found")
    update_form = await crud.update_form(form_id, form, session)
    return {"status": "ok", "form_id": update_form.id}

async def delete_form(form_id: int, owner_id: int, session: Session):
    delete_form = await crud.read_me_form(owner_id, form_id, session)
    if not delete_form:
        raise HTTPException(404, "Form not found")
    await crud.delete_form(form_id, session)
    return {"status": "ok"}

async def create_response(response: schemas.ResponseCreate, owner_id: int, session: Session):
    response_form = await crud.read_form(response.form_id, session)
    if not response_form:
        raise HTTPException(404, "Form not found")
    try:
        new_response = await crud.create_response(response, owner_id, session)
        return {"status": "ok", "response_id": new_response.id}
    except Exception as e:
        raise HTTPException(e.args[0], e.args[1])