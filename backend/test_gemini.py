from llm import get_llm


print("Connecting to Gemini...")

llm = get_llm()

print("Gemini model loaded.")

response = llm.invoke(
    "Explain what SQL is in two simple sentences."
)

print("\n========== GEMINI RESPONSE ==========")
print(response.content)
print("=====================================")