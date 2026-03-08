from pydantic import BaseModel, EmailStr


class SignupRequest(BaseModel):

    name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):

    email: EmailStr
    password: str


class UserResponse(BaseModel):

    id: int
    email: str
    name: str