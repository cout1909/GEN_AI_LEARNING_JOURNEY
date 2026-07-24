from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

mistral_model = init_chat_model("mistralai:mistral-large-latest")

# Memory list — holds the full conversation history
chat_history = [
    SystemMessage(content="You are a funny assistant and gives answer in short.")
]

print("start a chat")
print("\n=== enter 0 to end chat ===")

while True:
    prompt = input("\nyou: ")
    if prompt == "0":
        break

    # Add user message to memory
    chat_history.append(HumanMessage(content=prompt))

    # Send full history so far (this is what gives it "memory")
    response = mistral_model.invoke(chat_history)

    # Add model's reply to memory too
    chat_history.append(AIMessage(content=response.content))

    print("\nmistral:", response.content)