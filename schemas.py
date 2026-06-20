from pydantic import BaseModel,EmailStr
from typing import Optional
from enum import Enum
from bson import ObjectId

class Gender(str, Enum):
    male = "male"
    female = "female"
    other = "other"

class Status(str,Enum):
    married = "married"
    unmarried = "unmarried"

class User(BaseModel):
    email:EmailStr
    password:str

class UserDetails(BaseModel):
    userId:str
    fullName:Optional[str]=None
    dob:Optional[str]=None
    gender:Optional[Gender]=None
    profession:Optional[str]=None
    bio:Optional[str]=None
    status:Optional[Status]=None

class FolderCreate(BaseModel):
    name:str

class Folder(BaseModel):
    id:str

class FolderUpdate(BaseModel):
    id:str
    updateName:str

class Todo(BaseModel):
    folderId:str
    description:str

class TodoUpdate(BaseModel):
    id:str
    description:str

class TodoDelete(BaseModel):
    id:str

