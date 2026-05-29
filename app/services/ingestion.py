from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.config import settings

def extract_and_chunk_pdf(file_path: str) -> list[Document]:
    """
    Loads a PDF file and splits its text content into smaller, 
    semantically meaningful LangChain Document objects.
    """
    # 1. Load the PDF document into memory
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    
    # 2. Configure our structural text slicer
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        length_function=len
    )
    
    # 3. Slice the loaded document into pieces (returns a list of Document objects)
    chunks = text_splitter.split_documents(documents)
    
    return chunks