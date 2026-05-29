import os
from pathlib import Path

# 1. Establish the base root directory of your project
BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings:
    PROJECT_NAME: str = "IntelliDocs AI"
    
    # 2. Storage Paths
    UPLOAD_DIR: Path = BASE_DIR / "data" / "uploads"
    CHROMA_DIR: Path = BASE_DIR / "data" / "chromadb"
    
    # 3. RAG Fine-Tuning Knobs
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    OLLAMA_MODEL: str = "llama3"
# 4. Safety net: Ensure these folders exist right now on your machine
os.makedirs(Settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(Settings.CHROMA_DIR, exist_ok=True)

# 5. Instantiate the class so other files can import this single configuration
settings = Settings()