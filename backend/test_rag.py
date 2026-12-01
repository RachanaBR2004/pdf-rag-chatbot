from rag_chain import get_rag_components


retriever, llm = get_rag_components()


question = "What is a primary key?"


# Step 1: Retrieve relevant chunks from ChromaDB
documents = retriever.invoke(question)


print("Retrieved chunks:", len(documents))


# Step 2: Combine retrieved PDF content
context = "\n\n".join(
    document.page_content
    for document in documents
)


# Step 3: Send question + PDF context to Gemini
prompt = f"""
You are a PDF question-answering assistant.

Answer the question using ONLY the information provided
in the PDF context below.

Do not use outside knowledge.

If the answer cannot be found in the provided context,
say exactly:

"I could not find this information in the uploaded PDF."

PDF Context:
{context}

Question:
{question}
"""


response = llm.invoke(prompt)


print("\n========== ANSWER ==========")
print(response.content)


print("\n========== SOURCES ==========")

for document in documents:

    page_number = document.metadata.get("page_number")

    print("Page:", page_number)