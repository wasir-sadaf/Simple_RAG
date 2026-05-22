from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import GOOGLE_API_KEY, LLM_MODEL


def get_llm():
    return ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=0.2
    )


def generate_answer(llm, query, docs):
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a helpful assistant.
Use the context below to answer the question.

Context:
{context}

Question:
{query}

Answer:
"""

    return llm.invoke(prompt).content