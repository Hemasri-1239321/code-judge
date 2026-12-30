from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import create_tables, get_submissions, get_tests, save_submission
from runner import judge

app = FastAPI(title="Code Judge")
create_tables()

# the order form: what the user must send
class Submission(BaseModel):
    problem_id: int
    language: Literal["python", "java"]
    code: str

@app.get("/")
def home():
    return {"message": "Code judge is running"}

@app.post("/submit")
def submit(sub: Submission):
    tests = get_tests(sub.problem_id)
    if len(tests) == 0:
        raise HTTPException(status_code=404, detail="Problem not found")

    # run the hidden tests one by one, stop at the first wrong one
    for user_input, expected in tests:
        verdict = judge(sub.language, sub.code, user_input, expected)
        if verdict != "AC":
            break

    save_submission(sub.problem_id, sub.language, verdict)
    return {"verdict": verdict}

@app.get("/submissions")
def submissions():
    return get_submissions()
