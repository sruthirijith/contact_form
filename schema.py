from pydantic import BaseModel,EmailStr

class CreateContact(BaseModel):

    name:str
    email :EmailStr
    message:str