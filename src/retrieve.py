def get_retriever(vectorstore):
    return vectorstore.as_retriever(search_kwargs={"k": 4})


def retrieve_docs(retriever, query: str):
    return retriever.invoke(query)