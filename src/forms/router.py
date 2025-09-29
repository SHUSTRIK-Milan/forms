from typing import Annotated, List
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session

from .dependencies import get_session, get_current_user
from . import schemas
from . import service
from . import models

router = APIRouter()

# Таблица Users

@router.get("/users/me", response_model=schemas.UserRead, tags=["users"])
async def read_users_me(
    current_user: models.User = Depends(get_current_user)
):
    return current_user

@router.get("/users/me/forms", status_code=status.HTTP_200_OK, response_model=List[schemas.FormRead], tags=["users"])
async def read_me_forms(current_user: models.User = Depends(get_current_user), session: Session = Depends(get_session)):
    return await service.read_me_forms(current_user.id, session)

@router.get("/users/me/forms/{form_id}", status_code=status.HTTP_200_OK, response_model=List[schemas.FormRead], tags=["users"])
async def read_me_form(form_id: int, current_user: models.User = Depends(get_current_user), session: Session = Depends(get_session)):
    return await service.read_me_form(current_user.id, form_id, session)

# Авторизация и регистрация

@router.post("/login", response_model=schemas.Token, tags=["auth"])
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Session = Depends(get_session)
):
    access_token = await service.login(form_data, session)
    return schemas.Token(access_token=access_token)

@router.post("/register", response_model=schemas.UserRead, tags=["auth"])
async def register(user: schemas.UserCreate, session: Session = Depends(get_session)):
    return await service.register(user, session)

# Формы

@router.delete("/forms/{form_id}", status_code=status.HTTP_200_OK, tags=["forms"])
async def delete_form(form_id: int, session: Session = Depends(get_session), current_user: models.User = Depends(get_current_user)):
    return await service.delete_form(form_id, current_user.id, session)

@router.post("/forms", status_code=status.HTTP_201_CREATED, tags=["forms"])
async def create_form(
    form: schemas.FormCreate,
    session: Session = Depends(get_session),
    current_user: models.User = Depends(get_current_user)
):
    return await service.create_form(form, current_user.id, session)

@router.patch("/forms/{form_id}", status_code=status.HTTP_200_OK, tags=["forms"])
async def update_form(
    form_id: int,
    form: schemas.FormUpdate,
    session: Session = Depends(get_session),
    current_user: models.User = Depends(get_current_user)
):
    return await service.update_form(form_id, form, current_user.id, session)

@router.post("/forms/{form_id}", status_code=status.HTTP_201_CREATED, tags=["forms"])
async def create_response(
    response: schemas.ResponseCreate,
    session: Session = Depends(get_session),
    current_user: models.User = Depends(get_current_user)
):
    return await service.create_response(response, current_user.id, session)