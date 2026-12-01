
import os
import sys

import streamlit as st
import requests


# Get project root directory
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.append(PROJECT_ROOT)


from backend.pdf_loader import load_pdf
from backend.chunking import create_chunks
from backend.embeddings import get_embedding_model
from backend.vector_store import create_vector_store


# Streamlit page configuration
st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚"
)


st.title("📚 PDF RAG Chatbot")

st.write(
    "Upload a PDF and ask questions based on its content."
)


# PDF upload section
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    st.success(
        f"PDF uploaded: {uploaded_file.name}"
    )

    if st.button("Process PDF"):

        # Create absolute data folder path
        data_dir = os.path.join(
            PROJECT_ROOT,
            "data"
        )

        os.makedirs(data_dir, exist_ok=True)

        # Save uploaded PDF
        filename = os.path.basename(uploaded_file.name)

        pdf_path = os.path.join(
            data_dir,
            filename
        )

        with open(pdf_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        # Confirm PDF saving
        st.success("PDF saved successfully!")

        st.write("Saved PDF location:")
        st.code(pdf_path)

        # Show all PDFs in data folder
        pdf_files = [
            f for f in os.listdir(data_dir)
            if f.lower().endswith(".pdf")
        ]

        st.write("PDF files inside data folder:")

        for pdf in pdf_files:
            st.write("📄", pdf)

        # Process PDF
        with st.spinner("Processing PDF..."):

            # Step 1: Extract PDF text
            pages = load_pdf(pdf_path)

            # Step 2: Create chunks
            chunks = create_chunks(pages)

            if not chunks:
                st.error(
                    "No text could be extracted from this PDF. "
                    "It may be a scanned PDF."
                )

            else:

                # Step 3: Load embedding model
                embedding_model = get_embedding_model()

                # Step 4: Store chunks in ChromaDB
                create_vector_store(
                    chunks,
                    embedding_model
                )

                st.success(
                    "PDF processed successfully! ✅"
                )

                st.write(
                    f"Pages extracted: {len(pages)}"
                )

                st.write(
                    f"Chunks created: {len(chunks)}"
                )


# Question and answer section
st.divider()

st.subheader("Ask Questions About Your PDF")

question = st.text_input(
    "Enter your question:"
)


if st.button("Ask Question"):

    if question.strip():

        try:

            with st.spinner("Finding your answer..."):

                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={"question": question},
                    timeout=240
                )

            if response.status_code == 200:

                result = response.json()

                st.subheader("Answer")

                st.write(result["answer"])

                st.subheader("Source Pages")

                st.write(result["sources"])

            else:
                st.error(
                    f"Backend error: {response.status_code}"
                )

        except requests.exceptions.RequestException as error:

            st.error(
                f"Could not connect to FastAPI: {error}"
            )

    else:

        st.warning("Please enter a question.")
