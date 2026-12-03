from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ow_base_url: str = "http://localhost:8000"
    ow_api_key: str = ""
    wearlab_backend_port: int = 8085
    wearlab_frontend_port: int = 5173
    wearlab_db_path: str = "./data/wearlab_evaluations.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
