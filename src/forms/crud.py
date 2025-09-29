from datetime import datetime

from sqlmodel import Session, select

from . import models
from . import schemas
from .constants import QuestionType

# Таблица Users

async def create_user(user, session: Session):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

async def read_users(session: Session):
    users = session.exec(select(models.User)).all()
    return users

async def read_user(user_id: int, session: Session):
    user = session.get(models.User, user_id)
    return user

async def delete_user(user_id: int, session: Session):
    user = session.get(models.User, user_id)
    session.delete(user)
    session.commit()

# Авторизация и регистрация

async def read_user_by_email(email: str, session: Session):
    return session.exec(select(models.User).where(models.User.email == email)).first()

async def register(user: models.User, session: Session):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

# Таблица Forms

async def create_form(form: schemas.FormCreate, owner_id: int, session: Session):
    new_form = models.Form(
        title=form.title,
        desc=form.desc,
        created_at=datetime.now(),
        owner_id=owner_id
    )
    session.add(new_form)
    session.flush()

    for question in form.questions:
        new_question = models.Question(
            form_id=new_form.id,
            text=question.text,
            type=question.type,
        )
        session.add(new_question)
        session.flush()

        for option in question.options:
            new_option = models.Option(
                question_id=new_question.id,
                text=option.text,
            )
            session.add(new_option)
    session.commit()
    return new_form

async def read_form(form_id: int, session: Session):
    form = session.get(models.Form, form_id)
    return form

async def read_me_forms(owner_id: int, session: Session):
    forms = session.exec(select(models.Form).where(models.Form.owner_id == owner_id)).all()
    return forms

async def read_me_form(owner_id: int, form_id: int, session: Session):
    form = session.exec(select(models.Form).where(models.Form.owner_id == owner_id, models.Form.id == form_id)).all()
    return form

async def update_form(form_id: int, form: schemas.FormUpdate, session: Session):
    update_form = session.get(models.Form, form_id)

    if form.title: update_form.title = form.title
    if form.desc: update_form.desc = form.desc
    session.flush()

    for question in form.questions:
        update_question = session.get(models.Question, question.id)

        if not update_question:
            new_question = models.Question(
                form_id=form_id,
                text=question.text,
                type=question.type
            )
            session.add(new_question)
        else:
            if not question.text and not question.type and not question.options: session.delete(update_question)
            if question.text: update_question.text = question.text
            if question.type: update_question.type = question.type
            session.flush()

        for option in question.options:
            update_option = session.get(models.Option, option.id)

            if not update_option:
                new_option = models.Option(
                    question_id=update_question.id,
                    text=option.text
                )
                session.add(new_option)
            else:
                if option.text:
                    update_option.text = option.text
                else:
                    session.delete(update_option)
                session.flush()
    session.commit()
    return update_form

async def delete_form(form_id: int, session: Session):
    delete_form = session.get(models.Form, form_id)
    session.delete(delete_form)
    session.commit()

async def create_response(response: schemas.ResponseCreate, owner_id: int, session):
    new_response = models.Response(
        form_id=response.form_id,
        user_id=owner_id,
        created_at=datetime.now()
    )
    session.add(new_response)
    session.flush()
    session.refresh(new_response)

    for answer in response.answers:
        question = session.get(models.Question, answer.question_id)

        if not question:
            raise Exception(404, "Question not found")

        if QuestionType(question.type) == QuestionType.TEXT and len(answer.answer_options) > 0:
            raise Exception(400, f"Question {question.id} have text format: must have value, cannot have options")
        elif QuestionType(question.type) == QuestionType.RADIO and (len(answer.answer_options) > 1 or answer.value != None):
            raise Exception(400, f"Question {question.id} have radiobutton format: cannot have many 1 options and value")
        elif QuestionType(question.type) == QuestionType.CHECK and answer.value != None:
            raise Exception(400, f"Question {question.id} have radiobutton format: cannot have value")

        new_answer = models.Answer(
            respone_id=new_response.id,
            question_id=question.id,
            value=answer.value
        )
        session.add(new_answer)
        session.flush()

        for option_id in answer.answer_options:
            new_answer_option = models.AnswerOption(
                answer_id=new_answer.id,
                option_id=option_id
            )
            session.add(new_answer_option)
    session.commit()
    return new_response