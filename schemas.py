from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    class Config:
        orm_mode = True

class ProjectCreate(BaseModel):
    title: str

class ProjectOut(BaseModel):
    id: int
    title: str
    class Config:
        orm_mode = True
class AgentCreate(BaseModel):
    name: str

class AgentOut(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True
