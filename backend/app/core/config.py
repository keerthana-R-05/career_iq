from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CareerIQ API"
    secret_key: str = "development-secret-change-before-deployment"
    access_token_expire_minutes: int = 1440
    database_url: str = "sqlite:///./careeriq.db"
    frontend_origin: str = "http://localhost:5173"
    upload_dir: str = "uploads"
    openai_api_key: str = ""
    adzuna_app_id: str = ""
    adzuna_app_key: str = ""
    judge0_url: str = ""
    judge0_api_key: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
