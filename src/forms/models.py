from typing import Optional
import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKeyConstraint, Identity, Integer, PrimaryKeyConstraint, Text
from sqlmodel import Field, Relationship, SQLModel
from pydantic import EmailStr

class User(SQLModel, table=True):
    __tablename__ = "users"
    __table_args__ = (
        PrimaryKeyConstraint('id', name='Users_pkey'),
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    name: Optional[str] = Field(default=None, sa_column=Column('name', Text))
    email: Optional[EmailStr] = Field(default=None, sa_column=Column('email', Text, unique=True))
    password: Optional[str] = Field(default=None, sa_column=Column('password', Text))

    forms: list['Form'] = Relationship(back_populates='owners')
    respones: list['Response'] = Relationship(back_populates='users')


class Form(SQLModel, table=True):
    __tablename__ = "forms"
    __table_args__ = (
        ForeignKeyConstraint(['owner_id'], ['users.id'], name='Forms_owner_id_fkey'),
        PrimaryKeyConstraint('id', name='Forms_pkey')
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    title: Optional[str] = Field(default=None, sa_column=Column('title', Text))
    desc: Optional[str] = Field(default=None, sa_column=Column('desc', Text))
    created_at: Optional[datetime.datetime] = Field(default=None, sa_column=Column('created_at', DateTime))
    owner_id: Optional[int] = Field(default=None, sa_column=Column('owner_id', Integer))

    owners: Optional['User'] = Relationship(back_populates='forms')
    questions: list['Question'] = Relationship(back_populates='forms')
    respones: list['Response'] = Relationship(back_populates='forms')


class Question(SQLModel, table=True):
    __tablename__ = "questions"
    __table_args__ = (
        ForeignKeyConstraint(['form_id'], ['forms.id'], ondelete='CASCADE', onupdate='CASCADE', name='Questions_form_id_fkey'),
        PrimaryKeyConstraint('id', name='Questions_pkey')
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    form_id: Optional[int] = Field(default=None, sa_column=Column('form_id', Integer))
    text: Optional[str] = Field(default=None, sa_column=Column('text', Text))
    type: Optional[str] = Field(default=None, sa_column=Column('type', Text))

    forms: Optional['Form'] = Relationship(back_populates='questions')
    answers: list['Answer'] = Relationship(back_populates='questions')
    options: list['Option'] = Relationship(back_populates='questions')


class Response(SQLModel, table=True):
    __tablename__ = "respones"
    __table_args__ = (
        ForeignKeyConstraint(['form_id'], ['forms.id'], name='Respones_form_id_fkey', ondelete="CASCADE"),
        ForeignKeyConstraint(['user_id'], ['users.id'], name='Respones_user_id_fkey', ondelete="CASCADE"),
        PrimaryKeyConstraint('id', name='Respones_pkey')
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    form_id: Optional[int] = Field(default=None, sa_column=Column('form_id', Integer))
    user_id: Optional[int] = Field(default=None, sa_column=Column('user_id', Integer))
    created_at: Optional[datetime.datetime] = Field(default=None, sa_column=Column('created_at', DateTime))

    forms: Optional['Form'] = Relationship(back_populates='respones')
    users: Optional['User'] = Relationship(back_populates='respones')
    answers: list['Answer'] = Relationship(back_populates='respones')


class Answer(SQLModel, table=True):
    __tablename__ = "answers"
    __table_args__ = (
        ForeignKeyConstraint(['question_id'], ['questions.id'], name='Answers_question_id_fkey', ondelete="CASCADE"),
        ForeignKeyConstraint(['respone_id'], ['respones.id'], name='Answers_respone_id_fkey', ondelete="CASCADE"),
        PrimaryKeyConstraint('id', name='Answers_pkey')
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    respone_id: Optional[int] = Field(default=None, sa_column=Column('respone_id', Integer))
    question_id: Optional[int] = Field(default=None, sa_column=Column('question_id', Integer))
    value: Optional[str] = Field(default=None, sa_column=Column('value', Text))

    questions: Optional['Question'] = Relationship(back_populates='answers')
    respones: Optional['Response'] = Relationship(back_populates='answers')
    options: list['AnswerOption'] = Relationship(back_populates='answer')

class AnswerOption(SQLModel, table=True):
    __tablename__ = "answer_options"
    __table_args__ = (
        ForeignKeyConstraint(['answer_id'], ['answers.id'], ondelete="CASCADE"),
        ForeignKeyConstraint(['option_id'], ['options.id'], ondelete="CASCADE"),
        PrimaryKeyConstraint('answer_id', 'option_id', name='AnswerOption_pkey')
    )
    answer_id: int = Field(default=None, sa_column=Column('answer_id', Integer))
    option_id: int = Field(default=None, sa_column=Column('option_id', Integer))

    answer: Optional['Answer'] = Relationship(back_populates='options')
    option: Optional['Option'] = Relationship()

class Option(SQLModel, table=True):
    __tablename__ = "options"
    __table_args__ = (
        ForeignKeyConstraint(['question_id'], ['questions.id'], ondelete='CASCADE', onupdate='CASCADE', name='Options_question_id_fkey'),
        PrimaryKeyConstraint('id', name='Options_pkey')
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    question_id: Optional[int] = Field(default=None, sa_column=Column('question_id', Integer))
    text: Optional[str] = Field(default=None, sa_column=Column('text', Text))

    questions: Optional['Question'] = Relationship(back_populates='options')