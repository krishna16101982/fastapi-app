from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI Application"
    admin_email: str
    items_per_page: int = 10
    secret_key: str
    database_url: str

    class Config:
        env_file = ".env"

settings = Settings()