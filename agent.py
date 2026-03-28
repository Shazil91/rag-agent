from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI
from agents import set_tracing_disabled, function_tool, enable_verbose_stdout_logging

import os
from dotenv import load_dotenv

import cohere
from qdrant_client import QdrantClient

# Enable logs
enable_verbose_stdout_logging()

# Load environment variables
load_dotenv()
set_tracing_disabled(disabled=True)

# ------------------------
# Gemini via OpenAI SDK
# ------------------------
gemini_api_key = os.getenv("GEMINI_API_KEY")

provider = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",  # make sure this is available in your quota
    openai_client=provider,
)

# ------------------------
# Cohere embeddings
# ------------------------
cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))

def get_embeddings(text: str):
    response = cohere_client.embed(
        model="embed-english-v3.0",
        input_type="search_query",  # correct usage
        texts=[text],
    )
    return response.embeddings[0]

# ------------------------
# Qdrant client
# ------------------------
qdrant = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"),
)

# ------------------------
# Tool
# ------------------------
@function_tool
def retrieve(query: str):
    embedding = get_embeddings(query)

    result = qdrant.query_points(
        collection_name="humanoid_ai_book",
        query=embedding,
        limit=5,
    )

    return [
        point.payload.get("text", "")
        for point in result.points
    ]

# ------------------------
# Agent
# ------------------------
agent = Agent(
    name="Assistant",
    instructions="""
You are an AI tutor for the Physical AI & Humanoid Robotics textbook.

IMPORTANT:
- Always call the retrieve tool before answering.
- Use ONLY retrieved context to answer.
- If context is empty or irrelevant, say "I don't know".
""",
    model=model,
    tools=[retrieve],
)

# ------------------------
# Run
# ------------------------
result = Runner.run_sync(
    agent,
    input="what is Humanoid AI?",
)

print(result.final_output)
