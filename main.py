from fastapi import FastAPI
from pydantic import BaseModel
from runner import judge

app = FastAPI(title="Code Judge")

# the order form: what the user must send
class Submission(BaseModel):
    language: str
    code: str
    user_input: str
    expected: str

@app.get("/")
def home():
    return {"message": "Code judge is running"}

@app.post("/submit")
def submit(sub: Submission):
    verdict = judge(sub.language, sub.code, sub.user_input, sub.expected)
    return {"verdict": verdict}
