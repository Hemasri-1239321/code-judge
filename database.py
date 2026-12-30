import sqlite3

DB_FILE = "judge.db"

def run_query(query, values=()):
    con = sqlite3.connect(DB_FILE)
    rows = con.execute(query, values).fetchall()
    con.commit()
    con.close()
    return rows

def create_tables():
    run_query("create table if not exists problems (id integer primary key, title text)")
    run_query("create table if not exists tests (problem_id integer, input text, expected text)")
    run_query("create table if not exists submissions (id integer primary key, problem_id integer, language text, verdict text)")

    # add the first problem only once
    if len(run_query("select id from problems")) == 0:
        run_query("insert into problems values (1, 'Add Two Numbers')")
        run_query("insert into tests values (1, '2 3', '5')")
        run_query("insert into tests values (1, '10 20', '30')")
        run_query("insert into tests values (1, '-4 4', '0')")

def get_tests(problem_id):
    return run_query("select input, expected from tests where problem_id = ?", (problem_id,))

def save_submission(problem_id, language, verdict):
    run_query("insert into submissions (problem_id, language, verdict) values (?, ?, ?)",
              (problem_id, language, verdict))

def get_submissions():
    result = []
    for row in run_query("select id, problem_id, language, verdict from submissions order by id desc"):
        result.append({"id": row[0], "problem_id": row[1], "language": row[2], "verdict": row[3]})
    return result
