from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    name: str

class AnalysisRequest(BaseModel):
    mode: str = "target"
    target_role: str = ""
    job_description: str = ""
    resume_text: str = ""

class AnswerRequest(BaseModel):
    answers: dict

class LanguageRequest(BaseModel):
    language: str
    answers: list[str]
