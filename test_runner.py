from runner import judge, no_semicolon


def test_correct_answer():
    assert judge("python", "print(5)", "", "5") == "AC"


def test_wrong_answer():
    assert judge("python", "print(6)", "", "5") == "WA"

def test_too_slow():
    assert judge("python", "while True: pass", "", "5") == "TLE"

def test_crash():
    assert judge("python", "print(1/0)", "", "5") == "RE"

def test_java_does_not_compile():
    assert judge("java", no_semicolon, "2 3", "5") == "CE"