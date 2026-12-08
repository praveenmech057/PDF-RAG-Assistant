
# PDF RAG Assistant

## Project Overview
A Retrieval-Augmented Generation (RAG) application that reads PDF documents, retrieves relevant information, and generates answers using a locally running LLM.

## Technologies Used
- Python
- LangChain
- PyPDFLoader
- RecursiveCharacterTextSplitter
- Hugging Face Embeddings
- Sentence Transformers (all-MiniLM-L6-v2)
- ChromaDB
- Ollama
- Llama 3.2

## How It Works

1. Load PDF documents using PyPDFLoader.
2. Split documents into smaller chunks.
3. Generate embeddings using Hugging Face.
4. Store document embeddings in ChromaDB.
5. Retrieve the top 3 relevant chunks for a question.
6. Pass the retrieved context to Llama 3.2.
7. Generate an answer based on the retrieved context.

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

cd PDF-RAG-Assistant

Install dependencies:

pip install -r requirements.txt

## Ollama Setup

Install Ollama from https://ollama.com/

Download the model:

ollama pull llama3.2

## Run the Project

Place your PDF file in the project directory.

Run:

python main.py

## Example Question

Summarize this PDF.

## Future Improvements
- Support multiple PDF documents.
- Add a user interface using Streamlit.
- Implement persistent vector storage.
- Add source citations in generated answers.
- Improve retrieval using hybrid search and reranking.
