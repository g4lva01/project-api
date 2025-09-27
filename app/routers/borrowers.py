from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ... import crud, schemas, deps
from ...database import get_db

router = APIRouter(prefix="/borrowers", tags=["mutuários"])

@router.get("/", response_model=List[schemas.Borrower])
def read_borrowers(skip: int = 0, limit: int = 10, q: str = None, db: Session = Depends(get_db), current_user: schemas.User = Depends(deps.get_current_user)):
    if q:
        # Exemplo de filtro dinâmico
        borrowers = db.query(models.Borrower).filter(models.Borrower.nmSujeito.ilike(f"%{q}%")).offset(skip).limit(limit).all()
    else:
        borrowers = crud.get_borrowers(db, skip=skip, limit=limit)
    return borrowers

@router.post("/", response_model=schemas.Borrower)
def create_borrower(borrower: schemas.BorrowerCreate, db: Session = Depends(get_db), current_user: schemas.User = Depends(deps.get_current_admin)):
    return crud.create_borrower(db=db, borrower=borrower)

# Adicionar GET /{id}, PUT /{id}, DELETE /{id} com dependência de admin