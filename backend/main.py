from fastapi import FastAPI
from pydantic import BaseModel

from backend.pipeline import run_pipeline

app = FastAPI()

class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "TruthGuard AI Running"}

@app.post("/ask")
def ask_question(query: Query):

    result = run_pipeline(query.question)

    return result