import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    scores = list(map(int, data[1:1 + n]))

    k = n // 2                     # size of the smaller team
    total = sum(scores)

    # dp[i] – bitset of reachable sums with i elements
    dp = [0] * (k + 1)
    dp[0] = 1                      # only sum 0 with 0 elements

    for v in scores:
        for i in range(k, 0, -1):
            dp[i] |= dp[i - 1] << v

    bits = dp[k]
    best = total                   # worst possible difference

    b = bits
    while b:
        low = b & -b               # lowest set bit
        s = low.bit_length() - 1   # its position = sum value
        diff = abs(total - 2 * s)
        if diff < best:
            best = diff
            if best == 0:          # cannot get better
                break
        b ^= low                   # remove processed bit

    print(best)


if __name__ == "__main__":
    solve()
