def solve() -> None:
    import sys

    data = sys.stdin.read().strip().splitlines()
    if not data:
        return
    n = int(data[0])
    total = 0
    # prices
    B, L, D = 30, 60, 50
    for i in range(1, n + 1):
        s = data[i].strip()
        if s == "YYY":
            total += 120
        else:
            if s[0] == 'Y':
                total += B
            if s[1] == 'Y':
                total += L
            if s[2] == 'Y':
                total += D
    print(total)


if __name__ == "__main__":
    solve()
