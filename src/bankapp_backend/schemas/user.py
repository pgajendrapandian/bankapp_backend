from pydantic import BaseModel, ConfigDict, Field


class User(BaseModel):
    username: str = Field(min_length=2, max_length=30)
    password: str = Field(min_length=6, max_length=255)

    model_config = ConfigDict(from_attributes=True)


class UserCreate(User):
    pass


class Token(BaseModel):
    access_token: str
    token_type: str

    model_config = ConfigDict(from_attributes=True)
