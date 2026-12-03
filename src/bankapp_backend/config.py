from pydantic import SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: SecretStr
    secret_key: SecretStr
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    protected_route_secret: SecretStr


settings = Settings()
