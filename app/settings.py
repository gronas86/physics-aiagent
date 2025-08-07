from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    # Key for OpenAI API (should be specified in .env)
    openai_api_key: str

    # Setup host and port for FastAPI
    fastapi_host: str = "0.0.0.0"
    fastapi_port: int = 8000

    # Port for Streamlit UI
    streamlit_port: int = 8503

    class Config:
        # File where environment variables are stored
        env_file = "../.env"
        env_file_encoding = "utf-8"

# Create a single settings object that we import throughout the project
settings = Settings()  # type: ignore