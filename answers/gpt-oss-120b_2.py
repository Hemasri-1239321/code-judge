import sys

def solve() -> None:
    data = sys.stdin.read().strip().splitlines()
    if not data:
        return
    n = int(data[0])
    late_cnt = 0
    for i in range(1, n + 1):
        s = data[i]
        hh = int(s[0:2])
        mm = int(s[3:5])
        minutes = hh * 60 + mm
        if minutes > 22 * 60 or minutes < 5 * 60:
            late_cnt += 1
    print(late_cnt)

if __name__ == "__main__":
    solve()
