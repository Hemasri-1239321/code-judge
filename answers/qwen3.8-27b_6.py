import sys

def main():
    n = int(input())
    scores = list(map(int, input().split()))
    
    total = sum(scores)
    
    # We need to find a subset with sum as close to total/2 as possible
    # The difference will be total - 2 * subset_sum
    # We want to minimize |total - 2 * subset_sum|
    
    # DP: possible subset sums
    # Max sum is 60 * 100 = 6000
    max_sum = total
    dp = [False] * (max_sum + 1)
    dp[0] = True
    
    for s in scores:
        # Update dp in reverse to avoid using the same element twice
        for j in range(max_sum - s, -1, -1):
            if dp[j]:
                dp[j + s] = True
    
    # Find the subset sum closest to total/2
    half = total / 2
    best_diff = float('inf')
    
    for s in range(max_sum + 1):
        if dp[s]:
            diff = abs(total - 2 * s)
            if diff < best_diff:
                best_diff = diff
    
    print(best_diff)

main()
