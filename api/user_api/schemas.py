from pydantic import BaseModel
from typing import Optional


class UserCreate(BaseModel):
    name: str
    surname: Optional[str] = None
    username: str
    email: str
    password: str
    birthday: Optional[str] = None
    city: Optional[str] = None
