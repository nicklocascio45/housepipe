from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    alpha_vantage_api_key: str
    weather_api_key: str
    tomtom_api_key: str
    nytimes_app_id: str
    nytimes_api_key: str
    nytimes_api_secret: str
    recipe_api_key: str

    class Config:
        env_file = ".env"

settings = Settings()
