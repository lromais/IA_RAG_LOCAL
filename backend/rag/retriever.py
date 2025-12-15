from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(query, index, metadata, k=4):
    q_emb = model.encode([query])
    distances, indices = index.search(np.array(q_emb), k)

    results = []
    for idx in indices[0]:
        results.append(metadata[idx])

    return results
