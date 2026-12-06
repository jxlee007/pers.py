from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title = "ai backend - JXLEE")

class QuestionRequest(BaseModel):
    user_name: str
    question: str

    model_config = {
    "json_schema_extra": {
        "example": {
            "user_name": "JXLEE",
            "question": "What is RAG ??"
            }
        }
    }


# apis

@app.get("/")
# fnc
def health_check():
    return {
        "status": "online",
        "city": "BRD"
        }


@app.post("/ask")

def ask_question(data: QuestionRequest):
    return {
        "user": data.user_name,
        "question": data.question,
        "words": len(data.question.split())
    }
