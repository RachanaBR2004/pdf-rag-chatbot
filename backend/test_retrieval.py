from embeddings import get_embedding_model
from retriever import get_retriever


embedding_model = get_embedding_model()

retriever = get_retriever(embedding_model)


question = "What is a JOIN?"


results = retriever.invoke(question)


print("Number of retrieved chunks:", len(results))


for i, document in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")

    print("Page:", document.metadata.get("page_number"))

    print("Content:")
    print(document.page_content)