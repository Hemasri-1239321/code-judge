import database
database.DB_FILE = "test.db"   # tests use their own database

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

add = "a, b = map(int, input().split())\nprint(a + b)"

def submit(problem_id, code):
    return client.post("/submit", json={"problem_id": problem_id, "language": "python", "code": code})

def test_correct_code():
    assert submit(1, add).json() == {"verdict": "AC"}

def test_hidden_tests_catch_a_cheat():
    # print(5) passes only the first test (2 + 3)
    assert submit(1, "print(5)").json() == {"verdict": "WA"}

def test_unknown_problem():
    assert submit(99, add).status_code == 404
