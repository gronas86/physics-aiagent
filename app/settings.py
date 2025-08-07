from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    # Key for OpenAI API (should be specified in .env)
    openai_api_key: str
   # api_host: str

    # Setup host and port for FastAPI
    fastapi_host: str
    fastapi_port: int

    # Port for Streamlit UI
    streamlit_port: int

    class Config:
        # File where environment variables are stored
        env_file = "../.env"
        env_file_encoding = "utf-8"

# Create a single settings object that we import throughout the project
settings = Settings()  # type: ignore