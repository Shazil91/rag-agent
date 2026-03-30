# 🤖 RAG Agent using Qdrant + Cohere + Gemini

## 📌 Overview

This project is a **Retrieval-Augmented Generation (RAG) AI Agent** that answers questions using a **custom knowledge base**.

The system:

* Extracts content from a website (via sitemap)
* Converts text into embeddings using Cohere
* Stores vectors in Qdrant (Vector Database)
* Uses Gemini LLM to generate answers based on retrieved context

---

## 🧠 Key Features

✅ End-to-end RAG pipeline (Ingestion → Retrieval → Generation)
✅ Vector database integration using Qdrant
✅ Cohere embeddings for semantic search
✅ Gemini LLM (via OpenAI SDK compatibility layer)
✅ Tool-based agent architecture
✅ Website ingestion using sitemap parsing

---

## 🏗️ Architecture

```id="rag1"
        ┌──────────────┐
        │   Website     │
        │ (Sitemap URLs)│
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │ Text Extract │
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │  Embeddings  │ (Cohere)
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │   Qdrant DB  │
        └──────┬───────┘
               ▼
        ┌──────────────┐
        │   RAG Agent  │ (Gemini)
        └──────────────┘
```

---

## ⚙️ Tech Stack

### 🧠 AI / ML

* Gemini (LLM via OpenAI-compatible API)
* Cohere (Embeddings)

### 🗄️ Database

* Qdrant (Vector Database)

### ⚙️ Backend

* Python
* OpenAI Agents SDK

### 🌐 Data Processing

* Requests (web scraping)
* Trafilatura (content extraction)

---

## 📂 Project Structure

```id="rag2"
rag-agent/
├── agent.py          # RAG agent with retrieval tool
├── main.py           # Data ingestion pipeline
├── yt.py             # (Optional utilities)
├── pyproject.toml    # Dependencies
└── README.md
```

---

## 🔄 How It Works

### 1️⃣ Ingestion Pipeline (`main.py`)

* Fetch URLs from sitemap
* Extract clean text from pages
* Split into chunks
* Generate embeddings
* Store in Qdrant

Run ingestion:

```bash id="rag3"
python main.py
```

---

### 2️⃣ Retrieval + Generation (`agent.py`)

* User query → embedding
* Retrieve top results from Qdrant
* Pass context to Gemini model
* Generate final answer

Run agent:

```bash id="rag4"
python agent.py
```

---

## 🔧 Environment Setup

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
COHERE_API_KEY=your_cohere_api_key
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
```

---

## 📊 Vector Database

* Collection Name: `humanoid_ai_book`
* Embedding Size: `1024`
* Distance Metric: `Cosine Similarity`

---

## 🧪 Example Query

```text
What is Humanoid AI?
```

✅ Agent flow:

* Calls retrieval tool
* Fetches relevant chunks
* Generates answer using context

---

## 💼 What This Project Demonstrates

This project highlights my ability to:

* Build RAG-based AI systems
* Work with vector databases (Qdrant)
* Integrate LLMs into applications
* Design scalable data ingestion pipelines
* Implement tool-based AI agents

---

## 🚀 Future Improvements

* Add FastAPI interface (API for RAG agent)
* Dockerize the RAG pipeline
* Add streaming responses
* Implement hybrid search (keyword + vector)
* Add UI (Chat interface)

---

## 👨‍💻 Author

**Shazil Ali**

* GitHub: https://github.com/Shazil91

---

## ⭐ Final Note

This project is part of my journey into **AI Engineering + DevOps**, focusing on:

* Retrieval-Augmented Generation (RAG)
* Vector databases
* LLM-powered applications

If you like this project, feel free to ⭐ the repository!
