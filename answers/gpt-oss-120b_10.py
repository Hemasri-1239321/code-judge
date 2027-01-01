import sys

def solve() -> None:
    s = sys.stdin.readline().strip()
    if not s:
        return

    # ---------- tokenisation ----------
    tokens = []          # numbers (int) and operators (str) alternating
    i = 0
    L = len(s)
    while i < L:
        j = i
        while j < L and s[j].isdigit():
            j += 1
        tokens.append(int(s[i:j]))
        if j < L:
            tokens.append(s[j])   # '+', '*', '-'
        i = j + 1 if j < L else j

    # ---------- helper to evaluate one operator ----------
    def apply(tok, op):
        i = 0
        while i < len(tok):
            if tok[i] == op:
                left = tok[i - 1]
                right = tok[i + 1]
                if op == '+':
                    res = left + right
                elif op == '*':
                    res = left * right
                else:               # '-'
                    res = left - right
                # replace the three items by the result
                tok = tok[:i - 1] + [res] + tok[i + 2:]
                i = 0               # restart to keep left‑to‑right order
            else:
                i += 1
        return tok

    # ---------- three passes ----------
    tokens = apply(tokens, '+')
    tokens = apply(tokens, '*')
    tokens = apply(tokens, '-')

    # final result
    print(tokens[0])

if __name__ == "__main__":
    solve()
