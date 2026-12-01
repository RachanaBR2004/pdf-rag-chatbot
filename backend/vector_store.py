
import os
from langchain_chroma import Chroma


# Get project root directory
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

CHROMA_PATH = os.path.join(
    PROJECT_ROOT,
    "chroma_db"
)


def create_vector_store(chunks, embedding_model):

    print("Chunks received:", len(chunks))
    print("Chroma database path:", CHROMA_PATH)

    # Connect to ChromaDB
    vector_store = Chroma(
        collection_name="pdf_documents",
        embedding_function=embedding_model,
        persist_directory=CHROMA_PATH
    )

    # Get previously stored document IDs
    existing_data = vector_store.get()
    existing_ids = existing_data["ids"]

    # Remove old PDF chunks
    if existing_ids:
        vector_store.delete(ids=existing_ids)
        print("Old PDF data deleted successfully.")

    # Store new PDF chunks
    if chunks:
        vector_store.add_documents(chunks)
        print("New PDF data stored successfully.")

    # Verify stored chunks
    stored_data = vector_store.get()

    print("Total chunks stored:", len(stored_data["ids"]))

    return vector_store
