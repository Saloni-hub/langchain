from dotenv import load_dotenv
import wikipedia

# Set User-Agent BEFORE importing WikipediaRetriever
wikipedia.set_user_agent(
    "my-langchain-learning-app/1.0 (contact: 88742362sp@gmail.com)"
)


from langchain_community.retrievers import WikipediaRetriever


load_dotenv()

# Initialize the retriever (optional: set language and top_k)
retriever = WikipediaRetriever(top_k_results=2, lang="en")

# Define your query
query = "the geopolitical history of india and pakistan from the perspective of a chinese"

# Get relevant Wikipedia documents
docs = retriever.invoke(query)

# Print retrieved content
for i, doc in enumerate(docs):
    print(f"\n--- Result {i+1} ---")
    print(f"Content:\n{doc.page_content}...")  # truncate for display