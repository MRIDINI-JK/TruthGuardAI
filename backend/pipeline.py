from backend.llm import generate_answer
from backend.claim_extractor import extract_claims
from backend.retriever import retrieve_evidence
from backend.verifier import verify_claim
from backend.wiki_retriever import fetch_wikipedia

def hallucination_score(results):

    if len(results) == 0:
        return 0

    verified_count = 0

    for result in results:

        if (
            result["verification"]["status"]
            == "VERIFIED"
        ):
            verified_count += 1

    score = 100 - (
        (verified_count / len(results))
        * 100
    )

    return round(score, 2)
def run_pipeline(question):

    llm_response = generate_answer(question)

    claims = extract_claims(llm_response)

    results = []

    for claim in claims:

        evidence = retrieve_evidence(
            claim
        )

        verification = verify_claim(
            claim,
            evidence
        )

        results.append({
            "claim": claim,
            "evidence": evidence,
            "verification": verification
        })

    return {
        "question": question,
        "answer": llm_response,
        "results": results,
        "hallucination_score":
            hallucination_score(results)
    }