from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class BookModel(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key= True, autoincrement= True)
    title = Column(String(100), nullable= False, unique= True)
    price = Column(Float, nullable= False)

    author_id = Column(Integer, ForeignKey("author.id"), nullable= False)
    author = relationship("AuthorModel", back_populates="books")
    


