import os
from dotenv import load_dotenv

load_dotenv()
MODEL_NAME=os.getenv("OLLAMA_MODEL")

if not MODEL_NAME:
    raise ValueError("OLLAMA_MODEL not found in .env file.")