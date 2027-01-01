import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    times = list(map(int, data[1:1 + n]))
    times.sort()
    count = 0
    current_end = -1
    for t in times:
        if t > current_end:
            count += 1
            current_end = t + 59
    print(count)

if __name__ == "__main__":
    solve()
