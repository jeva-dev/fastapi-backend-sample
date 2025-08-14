from typing import Annotated, Optional
from pydantic import BaseModel, EmailStr, conint
from datetime import datetime


# User Schemas

class UserCreate(BaseModel):
    email : EmailStr
    password : str

class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

    model_config = {
        "from_attributes": True
    }


# Authentication

class UserLogin(BaseModel):
    email: EmailStr
    password : str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    id : Optional[str] = None

# Post Schema

class PostBase(BaseModel):
    title : str
    content : str
    published : bool = True

    model_config = {
        "from_attributes": True
    }   


class PostCreate(PostBase):
    pass


# Response Models
class Post(BaseModel):
    title : str
    content : str
    published : bool
    created_at : datetime
    owner_id : int    
    owner : UserOut

    model_config = {
        "from_attributes": True
    }

# Vote Models

class Vote(BaseModel):
    post_id : int
    dir: Annotated[int, conint(le=1)]

class PostOut(BaseModel):
    Post: Post
    votes: int

    model_config = {
        "from_attributes": True
    }