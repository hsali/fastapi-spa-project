from pydantic import BaseModel
from typing import Optional,List


class UserCreate(BaseModel):
    username: str
    email: Optional[str] = None
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: Optional[str] = None

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class Login(BaseModel):
    username: str
    password: str


class TrackingEvent(BaseModel):
    date: str
    status: str
    location: Optional[str] = None

class TrackingResponse(BaseModel):
    courier: str
    tracking_no: str
    status: str
    message: str
    events: List[TrackingEvent]