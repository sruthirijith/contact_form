from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import crud
import schema
import models
from database import get_db,engine

models.Base.metadata.create_all(bind=engine)

app= FastAPI(title="Contact form")

@app.post("/create_from")
def create_form(data:schema.CreateContact,
                db: Session=Depends(get_db)
                ):
    return crud.create_form(db,data)