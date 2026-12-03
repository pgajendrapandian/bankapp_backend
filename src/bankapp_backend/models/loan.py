from datetime import date

from sqlalchemy import Date, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..db import Base


class Loan(Base):
    __tablename__ = "loans"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    loan_date: Mapped[date] = mapped_column(Date)
    loan_amount: Mapped[float] = mapped_column(Float)
    principal_amount: Mapped[float] = mapped_column(Float)
    interest_amount: Mapped[float] = mapped_column(Float)
    active: Mapped[bool] = mapped_column(default=True)
    due_date: Mapped[date] = mapped_column(Date)
    borrower: Mapped["Borrower"] = relationship(back_populates="loans")
    borrower_id: Mapped[int] = mapped_column(
        ForeignKey("borrowers.id", ondelete="CASCADE")
    )
    transactions: Mapped[list["Transaction"]] = relationship()
