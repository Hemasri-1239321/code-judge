import subprocess
import tempfile


COMPILE_ERROR = -1
MAX_OUTPUT = 1_000_000


def run_in_box(image, folder, command, user_input):
    full_command = [
        "docker", "run",
        "--rm",                      # delete the box when it finishes
        "-i",                        # lets us send input into the box
        "--network", "none",         # no internet
        "--memory", "256m",          # max 256 MB
        "--cpus", "1",               # only 1 CPU core
        "--pids-limit", "64",        # max 64 processes
        "-v", folder,                # our folder inside the box
        image,
    ] + command
    # output goes to files, and we read only the first 1 MB
    with tempfile.TemporaryFile("w+", errors="replace") as out, \
         tempfile.TemporaryFile("w+", errors="replace") as err:
        result = subprocess.run(full_command, input=user_input, stdout=out, stderr=err, text=True)
        out.seek(0)
        err.seek(0)
        if result.returncode == 125:    # docker itself failed, not the code
            raise RuntimeError(err.read())
        return result.returncode, out.read(MAX_OUTPUT), err.read(MAX_OUTPUT)


def run_code(language, code, user_input):
    with tempfile.TemporaryDirectory() as folder:
        if language == "python":
            with open(folder + "/main.py", "w") as f:
                f.write(code)
            return run_in_box("python:3.12-slim", folder + ":/box:ro",
                              ["timeout", "-k", "1", "2", "python", "/box/main.py"], user_input)

        # java needs 2 boxes: first compile, then run
        with open(folder + "/Main.java", "w") as f:
            f.write(code)
        # no :ro here, because the compiler has to write Main.class in the folder
        exit_code, output, error = run_in_box("eclipse-temurin:21", folder + ":/box",
                                              ["timeout", "10", "javac", "/box/Main.java"], "")
        if exit_code != 0:
            return COMPILE_ERROR, output, error
        return run_in_box("eclipse-temurin:21", folder + ":/box:ro",
                          ["timeout", "-k", "1", "2", "java", "-cp", "/box", "Main"], user_input)

def judge(language, code, user_input, expected):
    exit_code, output, error = run_code(language, code, user_input)

    if exit_code == COMPILE_ERROR:
        return "CE"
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

add_java = """
import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner scn=new Scanner(System.in);
        int a=scn.nextInt();
        int b=scn.nextInt();
        System.out.println(a+b);
    }
}
"""

no_semicolon = add_java.replace("(a+b);", "(a+b)")

if __name__ == "__main__":
    print(judge("python", add, "2 3", "5"))               # AC
    print(judge("python", wrong, "2 3", "5"))             # WA
    print(judge("python", "while True: pass", "", "5"))   # TLE
    print(judge("python", "print(1/0)", "", "5"))         # RE
    print(judge("java", add_java, "2 3", "5"))            # AC
    print(judge("java", no_semicolon, "2 3", "5"))        # CE