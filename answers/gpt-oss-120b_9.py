import sys

# ---------- Fenwick Tree ----------
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, idx, delta):
        """add delta at position idx (1‑based)"""
        n = self.n
        bit = self.bit
        while idx <= n:
            bit[idx] += delta
            idx += idx & -idx

    def prefix_sum(self, idx):
        """sum of positions 1 .. idx (1‑based)"""
        s = 0
        bit = self.bit
        while idx:
            s += bit[idx]
            idx -= idx & -idx
        return s

    def find_kth(self, k):
        """return smallest idx such that prefix_sum(idx) >= k (1‑based)"""
        idx = 0
        bitmask = 1 << (self.n.bit_length())   # largest power of two >= n
        while bitmask:
            nxt = idx + bitmask
            if nxt <= self.n and self.bit[nxt] < k:
                k -= self.bit[nxt]
                idx = nxt
            bitmask >>= 1
        return idx + 1


# ---------- Main ----------
def solve() -> None:
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)

    if n == 1:
        print(1)
        return

    ft = Fenwick(n)
    for i in range(1, n + 1):
        ft.add(i, 1)          # all students are initially alive

    m = n                     # number of alive students
    cur = 0                   # index (0‑based) where counting starts
    k = 1                     # round number

    while m > 1:
        step = k % m
        if step == 0:
            step = m
        elim_index = (cur + step - 1) % m          # 0‑based among alive
        pos = ft.find_kth(elim_index + 1)          # real student number (1‑based)
        ft.add(pos, -1)                            # remove him
        m -= 1
        cur = elim_index % m if m else 0
        k += 1

    survivor = ft.find_kth(1)
    print(survivor)


if __name__ == "__main__":
    solve()
