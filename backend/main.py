from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.pipeline import run_pipeline

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "TruthGuard AI Running"}

@app.post("/ask")
def ask_question(query: Query):

    result = run_pipeline(query.question)

    return result