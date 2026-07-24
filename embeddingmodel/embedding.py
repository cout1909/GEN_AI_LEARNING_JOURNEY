from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import HuggingFaceEndpointEmbeddings

embed_model = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

text = "Why do parrots talk?"
vector = embed_model.embed_query(text)

print(vector)