import subprocess
import tempfile


def run_code(code, user_input):
    # save the submitted code in a temporary folder
    with tempfile.TemporaryDirectory() as folder:
        with open(folder + "/main.py", "w") as f:
            f.write(code)

        command = [
            "docker", "run",
            "--rm",                     
            "-i",                        
            "--network", "none",         
            "--memory", "256m",         
            "-v", folder + ":/box:ro",  
            "python:3.12-slim",
            "timeout", "2",            
            "python", "/box/main.py",
        ]
        result = subprocess.run(command, input=user_input, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr

def judge(code, user_input, expected):
    exit_code, output, error = run_code(code, user_input)

    if exit_code == 124:      
        return "TLE"
    if exit_code != 0:   
        return "RE"
    if output.strip() == expected.strip():    
        return "AC"
    return "WA"              
add = """
a, b = map(int, input().split())
print(a + b)
"""

wrong = """
a, b = map(int, input().split())
print(a - b)
"""

print(judge(add, "2 3", "5"))              
print(judge(wrong, "2 3", "5"))            
print(judge("while True: pass", "", "5"))  
print(judge("print(1/0)", "", "5"))       