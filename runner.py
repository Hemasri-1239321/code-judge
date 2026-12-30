import subprocess
import tempfile


def run_code(code, user_input):
    # save the submitted code in a temporary folder
    with tempfile.TemporaryDirectory() as folder:
        with open(folder + "/main.py", "w") as f:
            f.write(code)

        command = [
            "docker", "run",
            "--rm",                      # delete the box when it finishes
            "-i",                        # lets us send input into the box
            "--network", "none",         # no internet
            "--memory", "256m",          # max 256 MB
            "-v", folder + ":/box:ro",   # our folder inside the box, read only
            "python:3.12-slim",
            "timeout", "2",              # stop after 2 seconds
            "python", "/box/main.py",
        ]
        result = subprocess.run(command, input=user_input, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr


add = """
a, b = map(int, input().split())
print(a + b)
"""

print(run_code(add, "2 3"))
print(run_code("while True: pass", ""))
print(run_code("print(1/0)", ""))
print(run_code("x = 'a' * 10**9", ""))