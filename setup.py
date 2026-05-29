import os

folders = [
    "app/api",
    "app/services",
    "app/models",
    "app/core",
    "data/uploads",
    "data/chromadb"
]

files = [
    "app/__init__.py",
    "app/main.py",
    "app/api/__init__.py",
    "app/api/routes.py",
    "app/services/__init__.py",
    "app/services/ingestion.py",
    "app/services/embedding.py",
    "app/services/retrieval.py",
    "app/models/__init__.py",
    "app/models/schemas.py",
    "app/core/__init__.py",
    "app/core/config.py",
    ".env",
    ".gitignore",
    "requirements.txt"
]

# Create all folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create all files
for file in files:
    with open(file, 'w') as f:
        pass

print("✅ Project structure created successfully!")