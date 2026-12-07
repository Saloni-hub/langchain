from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

text = "What is the capital of India?"

docs = [
    "what is the capital of India?",
    "what is the capital of USA?",
    "what is the capital of China?"
]

# vector = embeddings.embed_query(text)
vector = embeddings.embed_documents(docs)
print(vector)