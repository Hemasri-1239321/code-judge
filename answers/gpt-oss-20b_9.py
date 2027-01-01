import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)
    survivor = 0  # 0‑based index for m = 1
    for m in range(2, n + 1):
        r = n - m + 1          # round number when there are m people left
        e = (r - 1) % m        # index of eliminated person (0‑based)
        survivor = (e + 1 + survivor) % m
    print(survivor + 1)

if __name__ == "__main__":
    main()
