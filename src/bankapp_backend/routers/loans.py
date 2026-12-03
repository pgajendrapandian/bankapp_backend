from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models.loan import Loan
from ..schemas.loan import LoanBase, LoanSummary

router = APIRouter(
    prefix="/loans",
    tags=["loans"],
    dependencies=[Depends(get_current_user)],
)


@router.get("", response_model=list[LoanSummary])
def get_loans(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return db.scalars(
        select(Loan).order_by(Loan.id).offset(skip).limit(limit)
    ).all()


@router.post("")
def create_loan(loan: LoanBase, db: Session = Depends(get_db)):
    new_loan = Loan(**loan.model_dump())
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    return new_loan


@router.patch("/{loan_id}")
def update_loan(loan_id: int, loan: LoanBase, db: Session = Depends(get_db)):
    existing_loan = db.query(Loan).filter(Loan.id == loan_id).first()
    if not existing_loan:
        return {"error": "Loan not found"}
    for key, value in loan.model_dump().items():
        setattr(existing_loan, key, value)
    db.commit()
    db.refresh(existing_loan)
    return existing_loan


@router.delete("/{loan_id}")
def delete_loan(loan_id: int, db: Session = Depends(get_db)):
    existing_loan = db.query(Loan).filter(Loan.id == loan_id).first()
    if not existing_loan:
        return {"error": "Loan not found"}
    db.delete(existing_loan)
    db.commit()
    return {"message": "Loan deleted successfully"}
