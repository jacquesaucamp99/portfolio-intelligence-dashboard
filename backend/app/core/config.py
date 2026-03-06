from pydantic_settings import BaseSettings, SettingsConfigDict

# This class defines the configuration settings for the application. 
# It uses Pydantic's BaseSettings to automatically read from environment variables and .env files. 
# The settings include the database URL, Finnhub API key, and application environment. 
# The model_config specifies that the settings should be loaded from a .env file and that any extra fields should be ignored.
class Settings(BaseSettings):
    database_url: str
    finnhub_api_key: str = ""
    app_env: str = "development"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()