import sys
from functools import lru_cache

def solve():
    input_data = sys.stdin.read().split()
    idx = 0
    n = int(input_data[idx]); idx += 1
    H = int(input_data[idx]); idx += 1
    
    topics = []
    for _ in range(n):
        h = int(input_data[idx]); idx += 1
        m = int(input_data[idx]); idx += 1
        topics.append((h, m))
    
    # We can study at most 2 topics half.
    # For each topic, we have 3 choices: skip, full, half.
    # But we can only use "half" at most 2 times total.
    
    # DP: dp[i][j][k] = max marks using first i topics, with j hours used, and k half-studies used.
    # i: 0..n, j: 0..H, k: 0..2
    
    # Initialize with -infinity
    NEG_INF = -10**9
    dp = [[[NEG_INF] * 3 for _ in range(H + 1)] for _ in range(n + 1)]
    dp[0][0][0] = 0
    
    for i in range(1, n + 1):
        h, m = topics[i - 1]
        half_h = (h + 1) // 2  # ceil(h/2)
        half_m = m // 2       # floor(m/2)
        
        for j in range(H + 1):
            for k in range(3):
                # Option 1: Skip topic i
                if dp[i-1][j][k] > dp[i][j][k]:
                    dp[i][j][k] = dp[i-1][j][k]
                
                # Option 2: Study topic i fully
                if j >= h:
                    if dp[i-1][j-h][k] + m > dp[i][j][k]:
                        dp[i][j][k] = dp[i-1][j-h][k] + m
                
                # Option 3: Study topic i half
                if k < 2 and j >= half_h:
                    if dp[i-1][j-half_h][k] + half_m > dp[i][j][k]:
                        dp[i][j][k] = dp[i-1][j-half_h][k] + half_m
    
    # Find the maximum marks with at most H hours
    ans = 0
    for j in range(H + 1):
        for k in range(3):
            if dp[n][j][k] > ans:
                ans = dp[n][j][k]
    
    print(ans)

solve()
