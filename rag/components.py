import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI

from env import CHUNK_SIZE, CHUNK_OVERLAP, TOP_K, GOOGLE_API_KEY

# Set API key
if GOOGLE_API_KEY:
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY


# 🔹 Load PDF
def load_pdf(file_path: str):
    loader = PyPDFLoader(file_path)
    return loader.load()


# 🔹 Split documents
def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )
    return splitter.split_documents(documents)


# 🔹 Embeddings
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )


# 🔹 Vector Store
def create_vectorstore(docs, embeddings):
    return FAISS.from_documents(docs, embeddings)


# 🔹 Retriever
def get_retriever(vectorstore):
    return vectorstore.as_retriever(
        search_kwargs={"k": TOP_K}
    )


# 🔹 LLM (Gemini)
def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.3
    )


# 🔹 Format context
def format_context(docs):
    return "\n\n".join([doc.page_content for doc in docs])