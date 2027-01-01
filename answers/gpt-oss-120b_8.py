import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    H = int(next(it))

    topics = []
    for _ in range(n):
        h = int(next(it))
        m = int(next(it))
        topics.append((h, m))

    NEG = -10 ** 9                     # sentinel for impossible states
    # dp[t][k] : max marks with exactly t hours and k half topics used
    dp = [[NEG] * 3 for _ in range(H + 1)]
    dp[0][0] = 0

    for h, m in topics:
        half_h = (h + 1) // 2          # ceil
        half_m = m // 2                # floor

        ndp = [[NEG] * 3 for _ in range(H + 1)]

        for t in range(H + 1):
            for k in range(3):
                cur = dp[t][k]
                if cur == NEG:
                    continue

                # 1) skip
                if cur > ndp[t][k]:
                    ndp[t][k] = cur

                # 2) take full
                nt = t + h
                if nt <= H and cur + m > ndp[nt][k]:
                    ndp[nt][k] = cur + m

                # 3) take half (if we still may)
                if k < 2:
                    nt = t + half_h
                    if nt <= H:
                        val = cur + half_m
                        if val > ndp[nt][k + 1]:
                            ndp[nt][k + 1] = val

        dp = ndp

    ans = max(dp[t][k] for t in range(H + 1) for k in range(3))
    print(ans)


if __name__ == "__main__":
    solve()
