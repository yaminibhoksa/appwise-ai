import os
from dotenv import load_dotenv, find_dotenv

# Force look for the .env file in parent directories and override memory variables
load_dotenv(find_dotenv(), override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
DATA_FILE_PATH = "data/app_data.json"
FAISS_INDEX_PATH = "data/faiss_idx"
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
GEMINI_MODEL_NAME = "gemini-2.5-flash"