import os
import json
import faiss
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDEX_FILE = os.path.join(BASE_DIR, "faiss_index", "career.index")
TEXT_FILE  = os.path.join(BASE_DIR, "faiss_index", "career_texts.json")

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3

model = SentenceTransformer(MODEL_NAME)

with open(TEXT_FILE, "r", encoding="utf-8") as f:
    texts = json.load(f)

index = faiss.read_index(INDEX_FILE)

def retrieve_context(query: str) -> str:
    q_emb = model.encode([query])
    _, idx = index.search(q_emb, TOP_K)

    context = "\n\n".join([texts[i] for i in idx[0]])
    return context
