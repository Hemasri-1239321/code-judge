import sys

def main():
    sys.setrecursionlimit(1_000_000)
    input_data = sys.stdin.read().strip().split()
    if not input_data:
        return
    it = iter(input_data)
    n = int(next(it))
    p = [0] + [int(next(it)) for _ in range(n)]  # 1-indexed

    res = [None] * (n + 1)
    visited = [False] * (n + 1)

    def dfs(u: int) -> int:
        if res[u] is not None:
            return res[u]
        if visited[u]:
            res[u] = -1
            return -1
        visited[u] = True
        if p[u] == 0:
            res[u] = 0
        else:
            val = dfs(p[u])
            res[u] = -1 if val == -1 else val + 1
        visited[u] = False
        return res[u]

    for i in range(1, n + 1):
        if res[i] is None:
            dfs(i)

    print(' '.join(str(res[i]) for i in range(1, n + 1)))

if __name__ == "__main__":
    main()
