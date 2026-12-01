from pdf_loader import load_pdf
from chunking import create_chunks


pdf_path = "data/sql basic to advance.pdf"

pages = load_pdf(pdf_path)

chunks = create_chunks(pages)

print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:5], start=1):

    print(f"\n--- Chunk {i} ---")
    print("Page:", chunk.metadata["page_number"])
    print(chunk.page_content)