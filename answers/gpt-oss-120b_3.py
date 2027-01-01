import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    minutes = list(map(int, data[1:1 + n]))
    minutes.sort()

    i = 0
    ans = 0
    while i < n:
        start = minutes[i]          # earliest uncovered minute
        ans += 1
        limit = start + 59          # last minute covered by this login
        i += 1
        while i < n and minutes[i] <= limit:
            i += 1

    print(ans)


if __name__ == "__main__":
    solve()
