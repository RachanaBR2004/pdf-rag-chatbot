from llm import get_llm
from embeddings import get_embedding_model
from retriever import get_retriever


def get_rag_components():

    embedding_model = get_embedding_model()

    retriever = get_retriever(embedding_model)

    llm = get_llm()

    return retriever, llm