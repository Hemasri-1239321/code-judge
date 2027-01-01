import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    p = [0] * (n + 1)
    for i in range(1, n + 1):
        p[i] = int(data[i])

    # 0 = unvisited, 1 = visiting (on current stack), 2 = done
    state = [0] * (n + 1)
    ans = [0] * (n + 1)          # will hold the final answers

    for i in range(1, n + 1):
        if state[i] != 0:
            continue

        stack = []
        cur = i
        while True:
            if state[cur] == 0:
                if p[cur] == 0:               # reached a root
                    ans[cur] = 0
                    state[cur] = 2
                    base = 0
                    break
                # ordinary vertex, go deeper
                state[cur] = 1
                stack.append(cur)
                cur = p[cur]
                continue
            elif state[cur] == 1:             # found a cycle
                base = -1
                break
            else:                             # state == 2, already known
                base = ans[cur]
                break

        # unwind the stored path
        while stack:
            v = stack.pop()
            state[v] = 2
            if base == -1:
                ans[v] = -1
            else:
                ans[v] = base + 1
                base = ans[v]

    # output
    out = ' '.join(str(ans[i]) for i in range(1, n + 1))
    sys.stdout.write(out)

if __name__ == "__main__":
    solve()
