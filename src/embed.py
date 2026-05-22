from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from config.settings import GOOGLE_API_KEY, EMBED_MODEL


def create_vectorstore(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBED_MODEL,
        google_api_key=GOOGLE_API_KEY
    )

    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore


def save_vectorstore(vectorstore, path="db/faiss_index"):
    vectorstore.save_local(path)


def load_vectorstore(path="db/faiss_index"):
    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBED_MODEL,
        google_api_key=GOOGLE_API_KEY
    )

    return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)