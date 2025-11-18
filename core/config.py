from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGO_URL=""
    MONGO_DATABASE=""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

setting = Settings()