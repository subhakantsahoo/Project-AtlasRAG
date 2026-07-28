from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str = "AtlasRAG"

    MONGODB_URI: str

    DATABASE_NAME: str

    class Config:
        env_file = ".env"


settings = Settings()