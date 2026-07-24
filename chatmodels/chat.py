from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model

# Initialize all three models
gemini_model = init_chat_model("google_genai:gemini-3.5-flash-lite")
groq_model = init_chat_model("groq:llama-3.3-70b-versatile")
mistral_model = init_chat_model("mistralai:mistral-large-latest")

prompt = "top universities to do ms in AI"

# Call Gemini
print("=== Gemini Response ===")
gemini_response = gemini_model.invoke(prompt)
print(gemini_response.content)

# Call Groq
print("\n=== Groq Response ===")
groq_response = groq_model.invoke(prompt)
print(groq_response.content)

# Call Mistral
print("\n=== Mistral Response ===")
mistral_response = mistral_model.invoke(prompt)
print(mistral_response.content)