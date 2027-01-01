import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    b = int(next(it))
    intervals = []
    for _ in range(n):
        s = int(next(it))
        e = int(next(it))
        intervals.append((s, e))

    # Sort by start time
    intervals.sort(key=lambda x: x[0])

    count = 0
    if intervals:
        cur_s, cur_e = intervals[0]
        for s, e in intervals[1:]:
            if s <= cur_e:          # overlapping or touching (inclusive)
                if e > cur_e:
                    cur_e = e
            else:
                # finalize current interval
                if cur_e - cur_s + 1 > b:
                    count += 1
                cur_s, cur_e = s, e
        # last interval
        if cur_e - cur_s + 1 > b:
            count += 1

    print(count)

if __name__ == "__main__":
    solve()
