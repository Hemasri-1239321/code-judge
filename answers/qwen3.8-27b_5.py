import sys
sys.setrecursionlimit(300000)

def main():
    n = int(input())
    p = list(map(int, input().split()))
    
    # p[i] is 1-indexed in the problem, but we'll use 0-indexed internally
    # p[i] = 0 means student i+1 wrote it alone
    # p[i] = j means student i+1 copied from student j (1-indexed)
    
    # Convert to 0-indexed: parent[i] = p[i] - 1 if p[i] != 0, else -1
    parent = [x - 1 if x != 0 else -1 for x in p]
    
    # We need to compute the depth (number of mistakes) for each student
    # If a student is in a cycle (and not reaching a root with parent -1), output -1
    
    # Use iterative approach with memoization
    # State: 0 = unvisited, 1 = visiting (in current path), 2 = done
    state = [0] * n  # 0: unvisited, 1: in progress, 2: done
    depth = [-1] * n  # depth[i] = number of mistakes, or -1 if in cycle
    
    for i in range(n):
        if state[i] == 2:
            continue
        
        # Traverse the chain from i
        path = []
        cur = i
        while True:
            if state[cur] == 2:
                # We've reached a node that's already computed
                break
            if state[cur] == 1:
                # We've found a cycle - all nodes in the current path from cur onwards are in a cycle
                # Find where cur appears in path
                cycle_start = path.index(cur)
                for j in range(cycle_start, len(path)):
                    depth[path[j]] = -1
                    state[path[j]] = 2
                # For nodes before cycle_start, they lead into a cycle, so they also get -1
                for j in range(cycle_start):
                    depth[path[j]] = -1
                    state[path[j]] = 2
                break
            # state[cur] == 0
            state[cur] = 1
            path.append(cur)
            if parent[cur] == -1:
                # Reached a root
                break
            cur = parent[cur]
        
        if state[i] == 2:
            continue
        
        # If we broke out because we reached a root (parent[cur] == -1)
        # The last node in path has parent -1, so its depth is 0
        # Then we can compute depths backwards
        if path and parent[path[-1]] == -1:
            # The last node in path is a root
            depth[path[-1]] = 0
            for j in range(len(path) - 2, -1, -1):
                depth[path[j]] = depth[path[j + 1]] + 1
            for j in path:
                state[j] = 2
        else:
            # This case should have been handled above (cycle case)
            # But just in case, mark as done
            for j in path:
                if state[j] != 2:
                    state[j] = 2
    
    print(' '.join(str(d) for d in depth))

main()
