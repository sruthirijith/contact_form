from fastapi import HTTPException
from sqlalchemy.orm import Session

import schema
import models

def email_exist(db:Session, email:str):
    return db.query(models.Contact).filter(models.Contact.email==email).first()

def create_form(db:Session,data:schema.CreateContact):
    if email_exist(db, email=data.email):
        raise HTTPException(
            status_code=409,
            detail="email already exist"
        )
    add_data =models.Contact(**data.model_dump())
    return {
        "message":"contact added successfully",
        "detail" :add_data
    }
