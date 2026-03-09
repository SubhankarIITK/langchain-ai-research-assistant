from rag.vector_store import create_vector_store


def get_retriever(chunks):

    vectordb = create_vector_store(chunks)

    retriever = vectordb.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    return retriever