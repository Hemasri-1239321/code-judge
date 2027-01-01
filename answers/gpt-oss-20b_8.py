#!/usr/bin/env python3
import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    H = int(next(it))
    # dp[hours][halves_used] = max marks
    dp = [[-1]*3 for _ in range(H+1)]
    dp[0][0] = 0
    for _ in range(n):
        h = int(next(it))
        m = int(next(it))
        half_h = (h + 1) // 2
        half_m = m // 2
        # iterate in reverse to avoid reuse
        for hours in range(H, -1, -1):
            for halves in range(2, -1, -1):
                cur = dp[hours][halves]
                if cur < 0:
                    continue
                # full study
                nh = hours + h
                if nh <= H:
                    if dp[nh][halves] < cur + m:
                        dp[nh][halves] = cur + m
                # half study
                if halves < 2:
                    nh = hours + half_h
                    if nh <= H:
                        if dp[nh][halves+1] < cur + half_m:
                            dp[nh][halves+1] = cur + half_m
    # find maximum marks within H hours and up to 2 halves
    ans = 0
    for hours in range(H+1):
        for halves in range(3):
            if dp[hours][halves] > ans:
                ans = dp[hours][halves]
    print(ans)

if __name__ == "__main__":
    solve()
