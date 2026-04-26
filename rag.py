import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from groq import Groq

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# FAISS setup
dimension = 384
index = faiss.IndexFlatL2(dimension)

chunks_store = []

def chunk_text(text, chunk_size=500):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])  # FIXED
        chunks.append(chunk)

    return chunks

def get_embeddings(text_list):
    return model.encode(text_list)

def store_embeddings(embeddings, chunks):
    global chunks_store
    chunks_store = chunks

    index.add(np.array(embeddings).astype('float32'))  # FIXED

def search(query_embedding, k=3):
    if len(chunks_store) == 0:
        return []  # ✅ prevent crash

    k = min(k, len(chunks_store))

    distances, indices = index.search(
        np.array([query_embedding]).astype('float32'), k
    )

    results = []
    for i in indices[0]:
        if i != -1 and i < len(chunks_store):
            results.append(chunks_store[i])

    return results
# Groq setup
client = Groq(api_key="API-KEY")

def get_answer(question, context):
    prompt = f"""
You are a helpful AI Study Assistant.

Use ONLY the context below to answer.
If answer is not present, say "Not found in document".

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

def build_context(chunks):
    return "\n\n".join(chunks)