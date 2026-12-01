from langchain_chroma import Chroma


def get_retriever(embedding_model):

    vector_store = Chroma(
        collection_name="pdf_documents",
        embedding_function=embedding_model,
        persist_directory="chroma_db"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever