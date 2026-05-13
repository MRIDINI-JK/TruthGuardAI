from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def verify_claim(claim, evidence_list):

    claim_embedding = model.encode([claim])

    evidence_embeddings = model.encode(evidence_list)

    similarities = cosine_similarity(
        claim_embedding,
        evidence_embeddings
    )[0]

    max_score = max(similarities)

    best_evidence = evidence_list[
        similarities.argmax()
    ]

    if max_score > 0.80:
        status = "VERIFIED"

    elif max_score > 0.60:
        status = "UNCERTAIN"

    else:
        status = "LIKELY FALSE"

    return {
        "status": status,
        "confidence": round(float(max_score), 2),
        "best_evidence": best_evidence
    }