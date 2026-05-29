from langchain_ollama import OllamaLLM
from app.services.embedding import get_vector_db
from app.core.config import settings

def query_document_assistant(user_question: str) -> str:
    """
    The brain of the query flow. It searches our database for context,
    builds a prompt, and uses our local Ollama model to answer.
    """
    
    # 1. Connect to our existing local vector database
    db = get_vector_db()
    
    # 2. Search the database for the top 3 most relevant document chunks
    relevant_docs = db.similarity_search(user_question, k=3)
    
    # 3. Extract the raw text from those chunks and stitch them together
    context_text = ""
    for doc in relevant_docs:
        context_text += doc.page_content + "\n\n"
        
    # 4. Construct a strict prompt template for the AI
    prompt = (
        f"You are an intelligent document assistant. Answer the user's question using ONLY the provided context below.\n"
        f"If the context does not contain the answer, say 'I cannot find the answer in the provided documents.'\n"
        f"Do not try to make up an answer.\n\n"
        f"Context:\n{context_text}\n"
        f"Question:\n{user_question}\n\n"
        f"Answer:"
    )
    
    # 5. Initialize our local Ollama connection pointing to llama3
    llm = OllamaLLM(model=settings.OLLAMA_MODEL, temperature=0.0)
    
    # 6. Fire the prompt to the local model and get the text back
    response = llm.invoke(prompt)
    
    return str(response)