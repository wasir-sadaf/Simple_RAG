from src.dataloader import load_documents
from src.chunk import chunk_documents
from src.embed import create_vectorstore, save_vectorstore, load_vectorstore
from src.retrieve import get_retriever, retrieve_docs
from src.llm import get_llm, generate_answer


DOC_PATH = "data/docs"
DB_PATH = "db/faiss_index"


def build_index():
    print("Loading docs...")
    docs = load_documents(DOC_PATH)

    print("Chunking...")
    chunks = chunk_documents(docs)

    print("Embedding + storing in FAISS...")
    vectorstore = create_vectorstore(chunks)

    save_vectorstore(vectorstore, DB_PATH)

    print("Index built.")


def ask(query):
    vectorstore = load_vectorstore(DB_PATH)

    retriever = get_retriever(vectorstore)
    docs = retrieve_docs(retriever, query)

    llm = get_llm()
    answer = generate_answer(llm, query, docs)

    print("\nANSWER:\n", answer)


def chat():
    vectorstore = load_vectorstore(DB_PATH)

    retriever = get_retriever(vectorstore)
    llm = get_llm()

    print("\nRAG Chat started (type 'exit' to quit)\n")

    while True:
        query = input("You: ")

        if query.lower() in ["exit", "quit", "q"]:
            print("Bye 👋")
            break

        docs = retrieve_docs(retriever, query)
        answer = generate_answer(llm, query, docs)

        print("\nBot:", answer)
        print("-" * 50)

if __name__ == "__main__":
    mode = input("build or ask? ")

    if mode == "build":
        build_index()
    else:
        chat()