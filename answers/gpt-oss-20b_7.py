import sys

def solve():
    s = sys.stdin.readline().strip()
    if not s:
        print(-1)
        return
    a = [int(ch) for ch in s]
    n = len(a)
    best = None

    for first in (0, 1):
        press = [0] * n
        press[0] = first
        for i in range(n - 1):
            prev = press[i - 1] if i > 0 else 0
            press[i + 1] = a[i] ^ press[i] ^ prev
        # check last light
        last_prev = press[n - 2] if n >= 2 else 0
        if a[n - 1] ^ press[n - 1] ^ last_prev == 0:
            cnt = sum(press)
            if best is None or cnt < best:
                best = cnt

    print(best if best is not None else -1)

if __name__ == "__main__":
    solve()
