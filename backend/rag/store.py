import faiss
import pickle
import os

STORE_PATH = "backend/workspace/vector_store"

os.makedirs(STORE_PATH, exist_ok=True)

def save_index(name, index, metadata):
    faiss.write_index(index, f"{STORE_PATH}/{name}.index")
    with open(f"{STORE_PATH}/{name}.meta", "wb") as f:
        pickle.dump(metadata, f)

def load_index(name):
    index = faiss.read_index(f"{STORE_PATH}/{name}.index")
    with open(f"{STORE_PATH}/{name}.meta", "rb") as f:
        metadata = pickle.load(f)
    return index, metadata
