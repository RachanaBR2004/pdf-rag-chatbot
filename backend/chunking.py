from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(pages):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    documents = []

    for page in pages:

        chunks = splitter.create_documents(
            [page["text"]]
        )

        for chunk in chunks:
            chunk.metadata["page_number"] = page["page_number"]

        documents.extend(chunks)

    return documents