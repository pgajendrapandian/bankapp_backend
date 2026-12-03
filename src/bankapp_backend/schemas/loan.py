from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from .transaction import Transaction


class LoanBase(BaseModel):
    borrower_id: int
    loan_date: date
    loan_amount: float
    principal_amount: float = Field(default_factory=lambda data: data["loan_amount"])
    interest_amount: float = Field(default_factory=lambda data: 0)
    due_date: date
    active: bool = True

    model_config = ConfigDict(from_attributes=True)


class Loan(LoanBase):
    id: int
    transactions: list[Transaction] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class LoanSummary(LoanBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class LoanCreate(LoanBase):
    pass
