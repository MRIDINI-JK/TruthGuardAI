from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline
import requests

import wikipedia

app = FastAPI()
import wikipedia


def generate_answer(question):

    try:

        wikipedia.set_lang("en")

        # SEARCH TOPIC
        search_results = wikipedia.search(question)

        if len(search_results) == 0:

            return {
                "success": False,
                "answer": "No reliable information found.",
                "sources": [],
                "summary": "No matching topic found."
            }

        topic = search_results[0]

        # FETCH PAGE
        page = wikipedia.page(
            topic,
            auto_suggest=False
        )

        # FETCH SUMMARY
        summary = wikipedia.summary(
            topic,
            sentences=3,
            auto_suggest=False
        )

        return {
            "success": True,
            "answer": summary,

            "sources": [
                {
                    "title": page.title,
                    "url": page.url
                }
            ],

            "summary": (
                f"Verified using Wikipedia article: "
                f"{page.title}"
            )
        }

    except wikipedia.exceptions.DisambiguationError as e:

        return {
            "success": False,
            "answer": "Query is ambiguous.",
            "sources": [],
            "summary": f"Multiple possible matches: {e.options[:5]}"
        }

    except wikipedia.exceptions.PageError:

        return {
            "success": False,
            "answer": "No matching Wikipedia page found.",
            "sources": [],
            "summary": "Could not verify information."
        }

    except Exception as e:

        print("WIKIPEDIA ERROR:", str(e))

        return {
            "success": False,
            "answer": "Failed to fetch answer.",
            "sources": [],
            "summary": str(e)
        }
# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ZERO SHOT CLASSIFIER
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

# REQUEST MODEL
class Query(BaseModel):
    question: str


# HOME ROUTE
@app.get("/")
def home():
    return {"message": "TruthGuard AI Running"}


# DUMMY AI ANSWER

# EXTRACT CLAIMS
def extract_claims(answer):

    sentences = answer.split(".")

    claims = []

    for sentence in sentences:

        cleaned = sentence.strip()

        if len(cleaned) > 10:
            claims.append(cleaned)

    return claims


# SEARCH EVIDENCE
def search_evidence(claim):

    try:

        results = wikipedia.search(claim)

        if not results:
            return "No evidence found."

        topic = results[0]

        evidence = wikipedia.summary(
            topic,
            sentences=2
        )

        return evidence

    except Exception as e:

            return str(e)
   


# VERIFY CLAIM
def verify_claim(claim, evidence):

    labels = ["true", "false"]

    result = classifier(
        sequences=claim,
        candidate_labels=labels
    )

    top_label = result["labels"][0]
    confidence = result["scores"][0]

    status = "SUPPORTED"

    if top_label == "false":
        status = "POSSIBLY FALSE"

    return {
        "status": status,
        "confidence": confidence,
        "reason": f"Prediction based on AI confidence.",
        "evidence": evidence
    }


# MAIN API
@app.post("/ask")
def ask_question(query: Query):

    question = query.question

    # FETCH REAL ANSWER
    response_data = generate_answer(question)

# HANDLE FAILURE
    if response_data["success"] is False:

        return {
            "answer": response_data["answer"],
            "summary": response_data["summary"],
            "sources": [],
            "hallucination_score": 0,
            "results": []
        }

    ai_answer = response_data["answer"]

    claims = extract_claims(ai_answer)

    results = []

    for claim in claims:

        evidence = search_evidence(claim)

        verification = verify_claim(
            claim,
            evidence
        )

        results.append({
            "claim": claim,
            "verification": verification,
            "evidence": evidence
        })

    if len(results) > 0:

        average_confidence = (
            sum(
                item["verification"]["confidence"]
                for item in results
            ) / len(results)
        )

    else:
        average_confidence = 0

    hallucination_score = round(
        100 - (average_confidence * 100),
        2
    )

    return {
        "answer": ai_answer,
        "summary": response_data["summary"],
        "sources": response_data["sources"],
        "hallucination_score": hallucination_score,
        "results": results
    }