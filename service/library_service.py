from sqlalchemy.orm import Session
from model.author_model import AuthorModel
from model.book_model import BookModel
from schema.library_schema import BookCreateSchema
from fastapi import HTTPException, status

def create_book(db: Session, product_in: BookCreateSchema):
    book = db.query(AuthorModel).filter(AuthorModel.id == product_in.author_id).first()

    if not book:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Tác giả author_id = {product_in.author_id} không tồn tại"
        )

    db_book = BookModel(**product_in.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
