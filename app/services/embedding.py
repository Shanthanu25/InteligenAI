from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.core.config import settings

# 1. Initialize the AI that does the translating
embedding_function = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)

def get_vector_db():
    """
    This function simply opens the connection to our database folder.
    We will use this later when a user asks a question and we need to search.
    """
    return Chroma(
        persist_directory=str(settings.CHROMA_DIR),
        embedding_function=embedding_function
    )

def store_chunks_in_db(chunks):
    """
    This is the engine. It takes the text chunks we made in Phase 1, 
    translates them into math, and saves them to the hard drive.
    """
    print(f"Embedding {len(chunks)} chunks... This might take a few seconds.")
    
    # Chroma takes our chunks, runs them through the embedding_function, 
    # and organizes them in our local folder.
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=str(settings.CHROMA_DIR)
    )
    
    return True