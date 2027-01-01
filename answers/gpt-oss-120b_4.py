import sys

def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    b = int(next(it))

    intervals = [(int(next(it)), int(next(it))) for _ in range(n)]
    intervals.sort()                     # sort by start, then end

    cnt = 0
    cur_start, cur_end = intervals[0]

    for s, e in intervals[1:]:
        if s <= cur_end:                 # overlap or touch
            if e > cur_end:
                cur_end = e
        else:                            # disjoint, finish current interval
            if cur_end - cur_start > b:
                cnt += 1
            cur_start, cur_end = s, e

    # last interval
    if cur_end - cur_start > b:
        cnt += 1

    sys.stdout.write(str(cnt))

if __name__ == "__main__":
    solve()
