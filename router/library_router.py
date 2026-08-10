from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schema.library_schema import BookCreateSchema, BookResponseSchema
from service import library_service

router = APIRouter(prefix="/api/v1/library", tags=["library comntroller"])

@router.post("", response_model= BookResponseSchema, status_code=status.HTTP_201_CREATED)
def create_new_book(product_in: BookCreateSchema, db: Session = Depends(get_db)):
    return library_service.create_book(db, product_in)