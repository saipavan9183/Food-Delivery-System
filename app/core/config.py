from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = PROJECT_ROOT / "app.db"
DEFAULT_DB_URL = f"sqlite:///{DEFAULT_DB_PATH.resolve().as_posix()}"
DATABASE_URL = os.getenv("DATABASE_URL") or DEFAULT_DB_URL
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)