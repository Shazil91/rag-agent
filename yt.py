import os
import cohere
from qdrant_client import QdrantClient
from dotenv import load_dotenv


load_dotenv()

cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))

qdrant = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

def get_embeddings(text):
    response = cohere_client.embed(
        model="embed-english-v3.0",
        input_type="search_query",
        texts=[text],
    )
    return response.embeddings[0]

def retrieve(query):
    embedding = get_embeddings(query)

    result = qdrant.query_points(
        collection_name="humanoid_ai_book",
        query=embedding,
        limit=5
    )

    return [point.payload.get("text", "") for point in result.points]

print(retrieve("What data do you have?"))