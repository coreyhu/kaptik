import os
import importlib.metadata
from dotenv import load_dotenv

load_dotenv()

__version__ = importlib.metadata.version("kaptik")

DATA_SERVER_URL = os.getenv("MALTA_SERVER_URL", "localhost:8822")
