from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)


def verify_claim(claim, evidence):

    # CREATE EMBEDDINGS
    claim_embedding = model.encode([claim])

    evidence_embedding = model.encode([evidence])

    # CALCULATE SIMILARITY
    similarity = cosine_similarity(
        claim_embedding,
        evidence_embedding
    )[0][0]

    confidence = round(float(similarity), 2)

    # STATUS
    if similarity > 0.60:
        status = "SUPPORTED"

    elif similarity > 0.40:
        status = "PARTIALLY SUPPORTED"

    else:
        status = "POSSIBLY FALSE"

    return {
        "status": status,
        "confidence": confidence,
        "reason": (
            f"Semantic similarity score: "
            f"{confidence}"
        ),
        "evidence": evidence
    }