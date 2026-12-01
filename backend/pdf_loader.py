import pymupdf


def load_pdf(pdf_path):
    document = pymupdf.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        pages.append({
            "text": text,
            "page_number": page_number
        })

    document.close()

    return pages