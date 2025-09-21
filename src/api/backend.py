"""FastAPI backend (starter). Run with: uvicorn src.api.backend:app --reload"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='automated_resume_relevance')

class ScoreRequest(BaseModel):
    jd_text: str
    resume_text: str

@app.post('/score')
def score(req: ScoreRequest):
    # Placeholder scoring logic
    return {'score': 0.5, 'explanation': 'stub'}
