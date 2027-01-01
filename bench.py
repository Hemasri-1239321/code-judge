import csv
import json
import os
import re

from groq import BadRequestError, Groq

from runner import judge

MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"]
KEY = open("groq_key.txt").read().strip()
client = Groq(api_key=KEY, max_retries=8)      # too many requests? it waits and tries again

def ask(model, statement):
    prompt = "Solve this problem in Python 3. Read the input with input() and print only the answer. "
    prompt += "The time limit is 2 seconds. Do not call any tools. "
    prompt += "Write your full program in one Python code block.\n\n" + statement
    for i in range(6):
        try:
            reply = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=i * 0.2,               # first try is 0, then change it a little
                max_completion_tokens=6000,
            )
            answer = reply.choices[0].message.content or ""
            if answer.strip() != "":
                return answer
            print("empty reply from", model, "- asking again")
        except BadRequestError as error:
            # sometimes gpt-oss sends the code in a wrong format, so ask again
            if "tool_use_failed" not in str(error) or i == 5:
                raise
            print("wrong format from", model, "- asking again")
    return ""

def get_code(answer):
    # models write the code between ``` and ```
    blocks = re.findall(r"```(?:python)?\n(.*?)```", answer, re.DOTALL)
    if len(blocks) > 0:
        return blocks[-1]
    return answer

def check(code, tests):
    if code.strip() == "":
        return "NO CODE"
    for test in tests:
        verdict = judge("python", code, test["input"], test["expected"])
        if verdict != "AC":
            return verdict
    return "AC"

def main():
    problems = json.load(open("problems.json"))
    os.makedirs("answers", exist_ok=True)
    judge("python", "print(1)", "", "1")       # open one box first, the first one is slow

    with open("results.csv", "w", newline="") as f:
        sheet = csv.writer(f)
        sheet.writerow(["model", "problem", "verdict"])
        for problem in problems:
            for model in MODELS:
                name = model.split("/")[1]
                path = f"answers/{name}_{problem['id']}.py"
                if not os.path.exists(path):   # ask only once, then use the saved answer
                    code = get_code(ask(model, problem["statement"]))
                    with open(path, "w") as answer_file:
                        answer_file.write(code)
                verdict = check(open(path).read(), problem["tests"])
                sheet.writerow([name, problem["title"], verdict])
                print(problem["id"], problem["title"], "|", name, "|", verdict)

if __name__ == "__main__":
    main()
