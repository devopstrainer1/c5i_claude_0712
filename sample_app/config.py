# Reads secrets from .env (to be moved into the secrets manager in Lab 9 Task 2)
import os
from pathlib import Path
for line in (Path(__file__).parent / ".env").read_text().splitlines():
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); os.environ.setdefault(k, v)
MODEL_API_KEY = os.environ["MODEL_API_KEY"]
VECTOR_STORE_TOKEN = os.environ["VECTOR_STORE_TOKEN"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
