from pydantic import BaseModel, EmailStr
from typing import List, Optional

from .constants import QuestionType

# Auth

class User(BaseModel):
    name: str
    email: EmailStr
    class Config:
        from_attributes = True

class UserCreate(User):
    password: str

class UserRead(User):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Forms

# Option
class Option(BaseModel):
    text: str
    class Config:
        from_attributes = True

class OptionRead(Option):
    id: int
    question_id: int

class OptionCreate(Option):
    pass

class OptionUpdate(Option):
    id: Optional[int] = None
    text: Optional[str] = None

# Question
class Question(BaseModel):
    text: str
    type: str
    class Config:
        from_attributes = True

class QuestionRead(Question):
    id: int
    form_id: int
    options: List[OptionRead] = []

class QuestionCreate(Question):
    options: List[OptionCreate] = []

class QuestionUpdate(Question):
    id: Optional[int] = None
    text: Optional[str] = None
    type: Optional[str] = None
    options: List[OptionUpdate] = []

# Form
class Form(BaseModel):
    title: str
    desc: Optional[str] = None
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "title": "Sample Form",
                "desc": "Description of the form",
                "questions": [
                    {
                        "text": "Your question?",
                        "type": "text",
                        "options": []
                    },
                    {
                        "text": "Your question?",
                        "type": "radio",
                        "options": [
                            {"text": "Radio Button 1"},
                        ]
                    },
                    {
                        "text": "Your question?",
                        "type": "check",
                        "options": [
                            {"text": "Checkbox 1"},
                        ]
                    }
                ]
            }
        }

class FormRead(Form):
    id: int
    questions: List[QuestionRead] = []
    
class FormCreate(Form):
    questions: List[QuestionCreate] = []

class FormUpdate(Form):
    title: Optional[str] = None
    questions: List[QuestionUpdate] = []

# Answer
class Answer(BaseModel):
    question_id: int
    value: Optional[str] = None
    answer_options: List[int] = []

class AnswerRead(Answer):
    id: int

class AnswerCreate(Answer):
    pass

# Response
class Response(BaseModel):
    form_id: int
    answers: List[AnswerCreate]

class ResponseRead(Response):
    pass

class ResponseCreate(Response):
    pass