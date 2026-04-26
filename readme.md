# 📚 DocuRAG AI

> 💡 An AI-powered study assistant that lets you chat with your PDFs using Retrieval-Augmented Generation (RAG).

---

## 🚀 Overview

**DocuRAG AI** is an intelligent document-based question answering system that allows users to upload PDF files and interact with them through natural language queries.

It leverages a **Retrieval-Augmented Generation (RAG)** pipeline to provide accurate, context-aware answers grounded in the document content instead of hallucinating.

---

## 🧠 Features

* 📄 Upload and process PDF documents
* 💬 Chat with your documents like ChatGPT
* 🔍 Semantic search using vector embeddings
* 🤖 Context-aware answers using LLMs (Groq)
* 📌 Source attribution (see relevant chunks)
* 🧠 Chat history memory
* ⚡ Fast responses (low latency via Groq API)
* 🎨 Clean chat-style UI with Streamlit

---

## 🏗️ Architecture

```
PDF → Text Extraction → Chunking → Embeddings → FAISS Vector DB
        ↓
    User Query → Embedding → Similarity Search → Context
        ↓
          LLM (Groq) → Final Answer
```

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **PDF Processing:** PyMuPDF
* **Embeddings:** SentenceTransformers (`all-MiniLM-L6-v2`)
* **Vector Database:** FAISS
* **LLM:** Groq (LLaMA / supported models)

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/MoNiMoNiSh18/docurag-ai.git
cd docurag-ai
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Add your Groq API key

Open `rag.py` and replace:

```python
client = Groq(api_key="YOUR_API_KEY")
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 📸 Demo

### 🖥️ Interface
<p align="center">
  <img src="screenshots/1.png" width="700"/>
</p>

---

### 📂 PDF Upload & Processing
<p align="center">
  <img src="screenshots/2.png" width="700"/>
</p>

---

### 🤖 AI Answer Output
<p align="center">
  <img src="screenshots/3.png" width="700"/>
</p>

---

### 📌 Context-Based Response
<p align="center">
  <img src="screenshots/4.png" width="700"/>
</p>

## 🧠 How It Works

1. Extracts text from uploaded PDFs
2. Splits text into smaller chunks
3. Converts chunks into embeddings
4. Stores embeddings in FAISS vector database
5. Retrieves relevant chunks using semantic search
6. Sends context to LLM for response generation

---

## 📂 Project Structure

```
docurag-ai/
│
├── app.py               # Streamlit UI
├── rag.py               # RAG pipeline logic
├── pdf_loader.py        # PDF text extraction
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📈 Future Improvements

* 🌐 Deploy as a public web app
* 📊 Add evaluation metrics (RAGAS)
* 🧠 Quiz/flashcard generator
* 📂 Multi-PDF support
* ⚡ Streaming responses
* 🔍 Hybrid search (BM25 + vector)

---

## 🧾 Resume Description

> Built **DocuRAG AI**, a Retrieval-Augmented Generation (RAG) based system for intelligent question answering over PDF documents. Implemented text extraction, chunking, embedding generation using SentenceTransformers, and FAISS-based semantic search. Integrated Groq-hosted LLMs for fast, context-aware response generation with a Streamlit-based chat interface and source attribution.

---

## 👨‍💻 Author

**MONISH V**

---

## ⭐ Show your support

If you found this project useful, give it a ⭐ on GitHub!
