from backend.rag import get_rag_answer


question = input("Ask a question about the PDF: ")


answer, sources = get_rag_answer(question)


print("\n========== ANSWER ==========")

print(answer)


print("\n========== SOURCES ==========")

for page in sources:
    print("Page:", page)