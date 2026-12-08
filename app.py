from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("Basic Python Program pdf.pdf")
documents = loader.load()
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


from langchain_chroma import Chroma

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings
)


retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")


question = "Summarize this PDF."

docs = retriever.invoke(question)

context = "\n\n".join([doc.page_content for doc in docs])

prompt = f"""
Answer only from the context.

Context:
{context}

Question:
{question}
"""

response = llm.invoke(prompt)

print(response.content)