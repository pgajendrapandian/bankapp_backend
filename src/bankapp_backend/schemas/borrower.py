from pydantic import BaseModel, ConfigDict, Field, field_validator

from .loan import Loan


class BorrowerBase(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def lowercase_name(cls, name: str) -> str:
        return name.lower()

    model_config = ConfigDict(from_attributes=True)


class BorrowerSummary(BorrowerBase):
    id: int
    loans: list[Loan] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class BorrowerSearch(BorrowerBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class BorrowerCreate(BorrowerBase):
    pass
