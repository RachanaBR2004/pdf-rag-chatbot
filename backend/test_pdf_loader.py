from pdf_loader import load_pdf


pdf_path ="data/sql basic to advance.pdf"

pages = load_pdf(pdf_path)

print("Total pages:", len(pages))

for page in pages:
    print("\n--- Page", page["page_number"], "---")
    print(page["text"][:500])