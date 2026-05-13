from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

def load_documents():
    with open("data/knowledge_base.txt", "r") as f:
        docs = f.read().split("\n\n")

    return docs

def create_index(docs):
    embeddings = model.encode(docs)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))

    return index

docs = load_documents()
index = create_index(docs)

def retrieve_evidence(query, k=2):
    query_embedding = model.encode([query])

    distances, indices = index.search(np.array(query_embedding), k)

    retrieved = [docs[i] for i in indices[0]]

    return retrieved