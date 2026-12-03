from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import exc, select
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models.borrower import Borrower
from ..schemas.borrower import BorrowerBase, BorrowerSearch, BorrowerSummary

router = APIRouter(
    prefix="/borrowers",
    tags=["borrowers"],
    dependencies=[Depends(get_current_user)],
)


@router.get("", response_model=list[BorrowerSummary])
def get_borrowers(db: Session = Depends(get_db)):
    return db.scalars(select(Borrower)).all()


@router.post("", response_model=BorrowerBase)
def create_borrowers(borrower: BorrowerBase, db: Session = Depends(get_db)):
    new_borrower = Borrower(**borrower.model_dump())
    try:
        db.add(new_borrower)
        db.commit()
        db.refresh(new_borrower)
    except exc.IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400, detail=("Borrower with this name already exists")
        )
    return new_borrower


@router.get("/{borrower_id}", response_model=BorrowerSummary)
def get_borrower(borrower_id: int, db: Session = Depends(get_db)):
    borrower = db.get(Borrower, borrower_id)
    if not borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    return borrower


@router.get("/search/", response_model=BorrowerSearch)
def search_borrower(name: str, db: Session = Depends(get_db)):
    found_borrower = db.scalars(
        select(Borrower).where(Borrower.name.contains(name.lower()))
    ).first()
    if not found_borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    return found_borrower


@router.put("/{borrower_id}", response_model=BorrowerSummary)
def update_borrower(
    borrower_id: int, borrower: BorrowerBase, db: Session = Depends(get_db)
):
    existing_borrower = db.get(Borrower, borrower_id)
    if not existing_borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    for key, value in borrower.model_dump().items():
        setattr(existing_borrower, key, value)
    db.commit()
    db.refresh(existing_borrower)
    return existing_borrower


@router.delete(
    "/{borrower_id}",
    status_code=204,
)
def delete_borrower(borrower_id: int, db: Session = Depends(get_db)):
    borrower = db.get(Borrower, borrower_id)
    if not borrower:
        raise HTTPException(status_code=404, detail="Borrower not found")
    db.delete(borrower)
    db.commit()
