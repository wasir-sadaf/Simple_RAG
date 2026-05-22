# 🧠 RAG System with Gemini + FAISS + LangChain

A minimal Retrieval-Augmented Generation (RAG) system built using:
- Google Gemini 2.5 Flash (LLM)
- Gemini Embeddings
- FAISS (vector database)
- LangChain (orchestration)

---

## ⚙️ Features

- Load documents (PDF / TXT)
- Chunk text into smaller segments
- Generate embeddings using Gemini
- Store vectors in FAISS index
- Retrieve relevant context using similarity search
- Generate answers using Gemini LLM
- Simple CLI chat interface

---

## 📁 Project Structure

```

rag/
├── config/
│   └── settings.py
│
├── src/
│   ├── dataloader.py
│   ├── chunk.py
│   ├── embed.py
│   ├── retrieve.py
│   └── llm.py
│
├── db/
│   └── faiss_index/
│
├── data/
│   └── docs/
│
├── main.py
├── .env.example
├── .gitignore
└── requirements.txt

````

---

## 🚀 Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/wasir-sadaf/rag-project.git
cd rag-project
````

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup environment variables

```bash
cp .env.example .env
```

Then add your API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

### 5. Add documents

Put your `.pdf` or `.txt` files inside:

```
data/docs/
```

---

## 🏗️ Build Index

Run this first to create vector embeddings:

```bash
python main.py
# choose: build
```

---

## 💬 Run Chat

```bash
python main.py
# choose: chat
```

Then ask questions like:

```
What is machine learning?
Explain whales
Summarize the document
```

---

## 🧠 How it works

```
Documents
   ↓
Chunking
   ↓
Embeddings (Gemini)
   ↓
FAISS Vector Store
   ↓
Similarity Search
   ↓
Context + LLM (Gemini 2.5 Flash)
   ↓
Answer
```

---

## ⚠️ Notes

* Do NOT commit `.env` or `db/`
* FAISS index is generated locally
* Ensure same embedding model is used during build & query

---

## 🔥 Tech Stack

* LangChain
* Google Gemini API
* FAISS
* Python

---

## 🚀 Future Improvements

* Chat memory (conversation history)
* Streaming responses
* FastAPI backend
* Web UI (React / Streamlit)
* Hybrid search (BM25 + FAISS)
* Reranking layer

