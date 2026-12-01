from pdf_loader import load_pdf
from chunking import create_chunks
from embeddings import get_embedding_model
from vector_store import create_vector_store


pdf_path = "data/sql basic to advance.pdf"


pages = load_pdf(pdf_path)

print("Pages:", len(pages))


chunks = create_chunks(pages)

print("Chunks:", len(chunks))


embedding_model = get_embedding_model()

print("Embedding model loaded.")


vector_store = create_vector_store(
    chunks,
    embedding_model
)

print("Documents stored in ChromaDB.")