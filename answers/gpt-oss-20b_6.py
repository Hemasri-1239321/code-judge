import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    scores = list(map(int, data[1:1+n]))
    total = sum(scores)
    k = n // 2  # choose the smaller team size

    dp = [0] * (k + 1)
    dp[0] = 1  # bit 0 set

    for a in scores:
        for i in range(k, 0, -1):
            dp[i] |= dp[i-1] << a

    bitset = dp[k]
    best = total  # maximum possible difference
    # iterate over all possible sums
    for s in range(total + 1):
        if (bitset >> s) & 1:
            diff = abs(total - 2 * s)
            if diff < best:
                best = diff
                if best == 0:
                    break

    print(best)

if __name__ == "__main__":
    main()
