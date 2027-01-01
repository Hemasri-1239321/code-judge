import sys

def main():
    expr = sys.stdin.readline().strip()
    if not expr:
        return

    # Tokenize: numbers and operators
    tokens = []
    num = []
    for ch in expr:
        if ch.isdigit():
            num.append(ch)
        else:
            tokens.append(int(''.join(num)))
            num = []
            tokens.append(ch)
    if num:
        tokens.append(int(''.join(num)))

    # Precedence: + highest, * middle, - lowest
    prec = {'+': 3, '*': 2, '-': 1}

    # Shunting-yard to RPN
    output = []
    op_stack = []
    for tok in tokens:
        if isinstance(tok, int):
            output.append(tok)
        else:  # operator
            while op_stack and prec[op_stack[-1]] >= prec[tok]:
                output.append(op_stack.pop())
            op_stack.append(tok)
    while op_stack:
        output.append(op_stack.pop())

    # Evaluate RPN
    stack = []
    for tok in output:
        if isinstance(tok, int):
            stack.append(tok)
        else:
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '*':
                stack.append(a * b)
            else:  # '-'
                stack.append(a - b)

    print(stack[0])

if __name__ == "__main__":
    main()
