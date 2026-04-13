from typing import Any, Optional

from pydantic import BaseModel, EmailStr, conint, constr


class ApiError(BaseModel):
    error: str
    message: str
    details: Any | None = None


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int


class ValidatedUser(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"

