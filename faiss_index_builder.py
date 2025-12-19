import os
import json
import numpy as np

# ===============================
# FAISS (with fallback safety)
# ===============================
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False
    from sklearn.neighbors import NearestNeighbors

from sentence_transformers import SentenceTransformer

# ===============================
# PATH CONFIG
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "data", "career_data.json")
INDEX_DIR = os.path.join(BASE_DIR, "faiss_index")
INDEX_FILE = os.path.join(INDEX_DIR, "career.index")
TEXT_FILE  = os.path.join(INDEX_DIR, "career_texts.json")

# ✅ SAFE MODEL (NO tf_keras, NO TensorFlow)
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# ===============================
# LOAD MODEL
# ===============================
print("🔹 Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)

# ===============================
# LOAD DATA
# ===============================
if not os.path.exists(DATA_FILE):
    raise FileNotFoundError("❌ career_data.json not found in backend/data/")

with open(DATA_FILE, "r", encoding="utf-8") as f:
    careers = json.load(f)

def format_career_text(c):
    return (
        f"Career: {c.get('career')}\n"
        f"Skills: {', '.join(c.get('skills', []))}\n"
        f"Salary: {c.get('salary')}\n"
        f"Education: {c.get('education')}\n"
        f"Description: {c.get('description')}"
    )

texts = [format_career_text(c) for c in careers]

# ===============================
# CREATE EMBEDDINGS
# ===============================
print("🔹 Creating embeddings...")
embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    show_progress_bar=True
)

# ===============================
# CREATE INDEX DIR
# ===============================
os.makedirs(INDEX_DIR, exist_ok=True)

# ===============================
# BUILD INDEX
# ===============================
if FAISS_AVAILABLE:
    print("✅ Using FAISS for indexing")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, INDEX_FILE)
else:
    print("⚠️ FAISS not available – using sklearn fallback")
    np.save(INDEX_FILE, embeddings)

# ===============================
# SAVE TEXT METADATA
# ===============================
with open(TEXT_FILE, "w", encoding="utf-8") as f:
    json.dump(texts, f, ensure_ascii=False, indent=2)

print("\n🎯 FAISS index build completed successfully!")
print(f"📁 Index file: {INDEX_FILE}")
print(f"📁 Text file : {TEXT_FILE}")
