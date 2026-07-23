from sqlalchemy import Integer, Column, text, String 


from database import Base

class Contact(Base):
    __tablename__ ="contact"

    id =Column(Integer, primary_key=True, nullable=False)
    name =Column(String(15), nullable=False)
    email = Column(String(15),nullable=False) 
    message =Column(String(100), nullable=False)