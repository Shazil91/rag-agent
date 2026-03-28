# main.py

import os
import requests
import xml.etree.ElementTree as ET
import trafilatura
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
import cohere
from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# Config
SITEMAP_URL = "https://physicalhumanoidaitextbook.vercel.app/sitemap.xml"
COLLECTION_NAME = "humanoid_ai_book"
EMBED_MODEL = "embed-english-v3.0"
CHUNK_SIZE = 1200

# Clients
cohere_client = cohere.Client(COHERE_API_KEY)
qdrant = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)


# ----------------- Functions ----------------- #

def get_all_urls(sitemap_url):
    """Fetch all URLs from a sitemap."""
    try:
        xml = requests.get(sitemap_url, timeout=10).text
    except Exception as e:
        print("[ERROR] Failed to fetch sitemap:", e)
        return []

    try:
        root = ET.fromstring(xml)
    except Exception as e:
        print("[ERROR] Failed to parse sitemap XML:", e)
        return []

    urls = []
    for child in root:
        loc_tag = child.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        if loc_tag is not None:
            urls.append(loc_tag.text)

    print(f"\nFOUND {len(urls)} URLS:")
    for u in urls:
        print(" -", u)
    return urls


def extract_text_from_url(url):
    """Extract readable text from a webpage."""
    try:
        html = requests.get(url, timeout=10).text
    except Exception as e:
        print("[ERROR] Failed to fetch URL:", url, e)
        return None

    text = trafilatura.extract(html)
    if not text:
        print("[WARNING] No text extracted from:", url)
        return None

    return text


def chunk_text(text, max_chars=CHUNK_SIZE):
    """Split text into smaller chunks for embeddings."""
    chunks = []
    while len(text) > max_chars:
        split_pos = text[:max_chars].rfind(". ")
        if split_pos == -1:
            split_pos = max_chars
        chunks.append(text[:split_pos].strip())
        text = text[split_pos + 2:].strip()  # skip period + space
    if text:
        chunks.append(text.strip())
    return chunks


def embed(text):
    """Generate embedding vector for a text chunk."""
    response = cohere_client.embed(
        model=EMBED_MODEL,
        input_type="search_document",  # correct type for storing text
        texts=[text],
    )
    return response.embeddings[0]


def create_collection():
    """Create or reset Qdrant collection for storing embeddings."""
    print("\nCreating Qdrant collection...")
    qdrant.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=1024,
            distance=Distance.COSINE
        ),
    )


def save_chunk_to_qdrant(chunk, chunk_id, url):
    """Save a single chunk as a vector in Qdrant."""
    vector = embed(chunk)
    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=chunk_id,
                vector=vector,
                payload={"text": chunk, "url": url}
            )
        ]
    )


def ingest_book():
    """Full ingestion pipeline: sitemap → chunks → embeddings → Qdrant."""
    urls = get_all_urls(SITEMAP_URL)
    if not urls:
        print("[ERROR] No URLs to process. Exiting.")
        return

    create_collection()
    global_id = 1

    for url in urls:
        print("\nProcessing URL:", url)
        text = extract_text_from_url(url)
        if not text:
            continue

        chunks = chunk_text(text)

        for ch in chunks:
            save_chunk_to_qdrant(ch, global_id, url)
            print(f" - Saved chunk {global_id} to Qdrant.")
            global_id += 1

    print(f"\nIngestion complete. Total chunks saved: {global_id - 1}")


# ----------------- Entry Point ----------------- #
if __name__ == "__main__":
    ingest_book()