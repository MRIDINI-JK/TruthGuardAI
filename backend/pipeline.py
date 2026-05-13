from backend.llm import generate_answer
from backend.claim_extractor import extract_claims
from backend.retriever import retrieve_evidence
from backend.verifier import verify_claim
from backend.wiki_retriever import fetch_wikipedia

def hallucination_score(results):

    verified = 0

    for r in results:

        if r["verification"]["status"] == "VERIFIED":
            verified += 1

    return round(
        100 - ((verified / len(results)) * 100),
        2
    )
def run_pipeline(question):

    llm_response = generate_answer(question)

    claims = extract_claims(llm_response)

    results = []

    for claim in claims:

        wiki_evidence = fetch_wikipedia(claim)

        evidence = [wiki_evidence]
        verification = verify_claim(claim, evidence)

        results.append({
            "claim": claim,
            "evidence": evidence,
            "verification": verification
        })

    return {
        "question": question,
        "answer": llm_response,
        "results": results
    }