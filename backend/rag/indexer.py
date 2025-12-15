from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_pages(pages):
    texts = [p["text"] for p in pages]
    embeddings = model.encode(texts)
    return embeddings
