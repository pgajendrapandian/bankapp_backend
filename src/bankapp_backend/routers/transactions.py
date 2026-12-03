from fastapi import APIRouter, Depends, Query
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from ..auth import get_current_user
from ..db import get_db
from ..models.loan import Loan
from ..models.transaction import Transaction
from ..schemas.transaction import Transaction as TransactionSchema
from ..schemas.transaction import TransactionCreate

router = APIRouter(
    prefix="/transactions",
    tags=["transactions"],
    dependencies=[Depends(get_current_user)],
)


@router.get("", response_model=list[TransactionSchema])
def get_transactions(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return db.scalars(
        select(Transaction)
        .order_by(Transaction.id)
        .offset(skip)
        .limit(limit)
    ).all()


@router.post("")
def create_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    new_transaction = Transaction(**transaction.model_dump())
    db.execute(
        update(Loan)
        .where(Loan.id == new_transaction.loan_id)
        .values(
            principal_amount=Loan.principal_amount - new_transaction.principal_amount,
            interest_amount=Loan.interest_amount + new_transaction.interest_amount,
        )
    )
    db.add(new_transaction)
    db.commit()
    loan = db.scalars(select(Loan).where(Loan.id == new_transaction.loan_id)).one()
    if loan.principal_amount == 0:
        db.execute(
            update(Loan).where(Loan.id == new_transaction.loan_id).values(active=False)
        )
        db.commit()
    db.refresh(new_transaction)
    return new_transaction


@router.patch("/{transaction_id}")
def update_transaction(
    transaction_id: int, transaction: TransactionCreate, db: Session = Depends(get_db)
):
    existing_transaction = db.get(Transaction, transaction_id)
    if not existing_transaction:
        return {"error": "Transaction not found"}
    db.execute(
        update(Loan)
        .where(Loan.id == existing_transaction.loan_id)
        .values(
            principal_amount=Loan.principal_amount
            + existing_transaction.principal_amount,
            interest_amount=Loan.interest_amount - existing_transaction.interest_amount,
        )
    )
    for key, value in transaction.model_dump().items():
        setattr(existing_transaction, key, value)
    db.execute(
        update(Loan)
        .where(Loan.id == existing_transaction.loan_id)
        .values(
            principal_amount=Loan.principal_amount - transaction.principal_amount,
            interest_amount=Loan.interest_amount + transaction.interest_amount,
        )
    )
    db.commit()
    db.refresh(existing_transaction)
    return existing_transaction


@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    existing_transaction = db.get(Transaction, transaction_id)
    if not existing_transaction:
        return {"error": "Transaction not found"}
    db.execute(
        update(Loan)
        .where(Loan.id == existing_transaction.loan_id)
        .values(
            principal_amount=Loan.principal_amount
            + existing_transaction.principal_amount,
            interest_amount=Loan.interest_amount - existing_transaction.interest_amount,
        )
    )
    db.delete(existing_transaction)
    db.commit()
    return {"message": "Transaction deleted successfully"}
