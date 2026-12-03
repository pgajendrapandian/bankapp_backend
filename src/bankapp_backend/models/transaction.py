from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from ..db import Base


class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    transaction_date: Mapped[date] = mapped_column()
    loan_id: Mapped[int] = mapped_column(ForeignKey("loans.id", ondelete="CASCADE"))
    principal_amount: Mapped[float] = mapped_column()
    interest_amount: Mapped[float] = mapped_column()
    amount_paid: Mapped[float] = mapped_column()
