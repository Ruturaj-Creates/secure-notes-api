from pydantic import BaseModel

#user
class UserCreate(BaseModel):
    username:str
    email:str
    password:str

class UserLogin(BaseModel):
    email:str
    password:str

#note
class NoteCreate(BaseModel):
    title:str
    content:str
    