
from dotenv import load_dotenv
import time
from functools import lru_cache

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from backend.embeddings import get_embedding_model
from langchain_chroma import Chroma


# Connect to ChromaDB only once
@lru_cache(maxsize=1)
def get_vector_store():

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name="pdf_documents",
        embedding_function=embedding_model,
        persist_directory="chroma_db"
    )

    return vector_store


# Initialize Gemini only once
@lru_cache(maxsize=1)
def get_llm():

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite"
    )

    return llm


def get_rag_answer(question):

    start = time.time()

    print("STEP 1: Starting RAG...")

    # Step 1: Load existing vector store
    vector_store = get_vector_store()

    print("STEP 2: Vector store loaded:", time.time() - start)

    # Step 2: Retrieve relevant PDF chunks
    retrieved_docs = vector_store.similarity_search(
        question,
        k=3
    )

    print("STEP 3: PDF retrieval completed:", time.time() - start)

    # Step 3: Create PDF context
    context = ""

    print("\n========== RETRIEVED PDF CONTENT ==========")

    for doc in retrieved_docs:

        page_number = doc.metadata.get("page_number")

        print(f"\nPage {page_number}:")
        print(doc.page_content)

        context += (
            f"\nPage {page_number}:\n"
            f"{doc.page_content}\n"
        )

    print("\n========== END OF PDF CONTENT ==========\n")

    # Step 4: Reuse Gemini model
    llm = get_llm()

    prompt = f"""
You are a PDF question-answering assistant.

Answer the question using ONLY the information
provided in the PDF context below.

If the answer is not present in the context,
say:

"I could not find this information in the uploaded PDF."

PDF CONTEXT:
{context}

QUESTION:
{question}

Give a clear and concise answer.
"""

    print("STEP 4: Sending question to Gemini...")
    print("PROMPT LENGTH:", len(prompt), "characters")

    response = llm.invoke(prompt)

    print("STEP 5: Gemini response received:", time.time() - start)

    # Step 5: Extract clean answer text
    answer = response.content

    if isinstance(answer, str):
        pass

    elif isinstance(answer, list):

        answer = "".join(
            item.get("text", "")
            for item in answer
            if isinstance(item, dict)
        )

    else:
        answer = str(answer)

    # Step 6: Collect source pages
    sources = []

    for doc in retrieved_docs:

        page_number = doc.metadata.get("page_number")

        if page_number not in sources:
            sources.append(page_number)

    return answer, sources
