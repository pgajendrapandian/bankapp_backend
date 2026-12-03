from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class TransactionBase(BaseModel):
    transaction_date: date
    loan_id: int
    principal_amount: float
    interest_amount: float
    amount_paid: float = Field(
        default_factory=lambda data: data["principal_amount"] + data["interest_amount"]
    )

    model_config = ConfigDict(from_attributes=True)


class Transaction(TransactionBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class TransactionCreate(TransactionBase):
    pass
