from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class AuthorModel(Base):
    __tablename__ = "author"

    id = Column(Integer, primary_key= True, autoincrement= True)
    name = Column(String(100), nullable= False)
    email = Column(String(100), nullable= False)

    books = relationship("BookModel", back_populates="author")