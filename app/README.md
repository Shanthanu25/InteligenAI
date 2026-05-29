# inteligenai 🤖

inteligenai is a production-style, privacy-focused, offline Retrieval-Augmented Generation (RAG) backend framework. Built using FastAPI, LangChain, ChromaDB, and Llama 3 (via Ollama), it enables users to upload private PDF documents and query their contents securely. The entire pipeline runs completely locally on your machine, ensuring 100% data privacy with zero external API dependencies or data leakage risks.

## 🚀 Key Features

* **Asynchronous Document Ingestion:** Handles binary PDF parsing and translates content streams using type-safe asynchronous hooks.
* **Semantic Overlap Chunking:** Utilizes a recursive character text-splitting pipeline to chop text while preserving contextual boundaries and cross-chunk coherence.
* **Local On-Disk Vector Storage:** Computes semantic text embeddings locally via an open-source encoder and indexes them directly into a persistent vector database framework.
* **Deterministic Inference Guardrails:** Connects directly to an offline LLM running at a flat `0.0` temperature to ensure completely factual, deterministic, and non-hallucinatory document summaries.
* **Fully Validated REST API Architecture:** Exposes data schemas behind rigid Pydantic models through a fully documented asynchronous ASGI server layer.

---

## 🏗️ System Architecture & Data Flow

1.  **Ingestion:** The user submits a PDF file via the API. The system validates the type, handles the file stream asynchronously, and extracts raw text using structural document loaders.
2.  **Chunking:** The continuous string data is broken down into 500-character blocks with a 50-character sliding boundary overlap to maintain continuity.
3.  **Vector Mapping:** Text blocks are run through a local sentence-transformer to produce multidimensional math arrays (Embeddings) representing conceptual meaning.
4.  **Indexing:** The calculated array vectors are safely indexed inside a local `ChromaDB` collection.
5.  **Retrieval & LLM Hook:** When a query is initiated, the database performs a vector similarity calculation to extract the top corresponding text nodes. These nodes are compiled inside a rigid structural prompt context and evaluated by an offline instance of Llama 3.

---

## 🛠️ Technology Stack

* **Backend Framework:** FastAPI (ASGI Server)
* **Orchestration:** LangChain
* **Vector Database:** ChromaDB (Native Local Storage)
* **Local Inference Engine:** Ollama (Running Llama 3)
* **Embedding Model:** HuggingFace `all-MiniLM-L6-v2`
* **Data Validation:** Pydantic v2

---

## 🏃‍♂️ How to Run and Test Locally

### 1. Prerequisites
Ensure you have Python 3.10+ installed along with Ollama.

### 2. Boot up the Model Brain
Open a separate terminal window and start your local open-source language model service:
```bash
ollama run llama3


3. Initialize Your Environment & Start the Server
Navigate to your project root folder, activate your virtual environment, and execute the Uvicorn ASGI process:

Bash
# Activate your local virtual environment
.\venv\Scripts\activate

# Launch the FastAPI live server process
uvicorn app.main:app --reload --reload-dir app
4. Accessing the Interactive Interface
The application exposes a standard, interactive Swagger UI system for manual testing.

⚠️ Crucial Access Rule: When you launch the server, the base URL will default to a local host. To view, upload, and test your code, you must append /docs manually to your local network address in your browser:

👉 http://127.0.0.1:8000/docs (or http://localhost:8000/docs)

📸 API Interaction Guide (How to Test)
Once inside the interactive Swagger dashboard webpage, follow these simple execution sequences:

Step 1: Document Processing (POST /api/upload)
Click to expand the green POST /api/upload service block.

Click the "Try it out" button.

Use the "Choose File" widget to upload any local PDF document from your file manager.

Click the large blue "Execute" button.

Confirm a successful green 200 server response payload containing your generated chunk metrics.

Step 2: Document Context Querying (POST /api/ask)
Scroll down and expand the blue POST /api/ask service block.

Click the "Try it out" button.

Modify the JSON text body to input your natural language question:

JSON
{
  "question": "Summarize the core concepts of the uploaded document in 3 sentences."
}
Click "Execute". The local hardware will process the request and output your securely isolated answer in seconds.


![inteligenai API Dashboard](Dashboard.jpeg)