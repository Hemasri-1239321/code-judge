import sys

def solve_one(a, first_press):
    n = len(a)
    p = [0] * n
    p[0] = first_press
    # compute presses for i = 1 .. n-1
    for i in range(1, n):
        left = p[i - 2] if i >= 2 else 0
        p[i] = a[i - 1] ^ p[i - 1] ^ left
    # check last room
    last_left = p[n - 2] if n >= 2 else 0
    if (a[n - 1] ^ p[n - 1] ^ last_left) == 0:
        return sum(p)
    return None  # impossible with this first press

def main():
    s = sys.stdin.readline().strip()
    a = [1 if ch == '1' else 0 for ch in s]
    best = None
    for first in (0, 1):
        res = solve_one(a, first)
        if res is not None:
            if best is None or res < best:
                best = res
    print(best if best is not None else -1)

if __name__ == "__main__":
    main()
