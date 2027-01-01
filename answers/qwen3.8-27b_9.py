import sys

def solve():
    n = int(input())
    if n == 1:
        print(1)
        return
    
    # We need to simulate the Josephus-like problem where in round k, we count k students
    # and the k-th one leaves.
    # n can be up to 1,000,000, so we need an efficient approach.
    # 
    # Let's think about this differently. We have a circle of n students.
    # In round 1: count 1, remove the 1st (student 1).
    # In round 2: count 2 starting from next, remove the 2nd.
    # In round 3: count 3 starting from next, remove the 3rd.
    # ...
    # In round k: count k starting from next, remove the k-th.
    #
    # This is a variant of the Josephus problem. Let's simulate it efficiently.
    # For n up to 1e6, a direct simulation with a list might be too slow if we do it naively.
    # But let's think: the total number of removals is n-1. Each removal in round k involves
    # counting k students. The total work is sum of k for k=1 to n-1 which is O(n^2) = 5e11, too slow.
    #
    # We need a smarter approach. Let's use a Fenwick tree or segment tree to find the k-th alive student.
    # 
    # Actually, let's reconsider. We can use a balanced BST or a Fenwick tree to track alive students.
    # With a Fenwick tree, we can find the k-th alive student in O(log n) time, and mark a student as removed in O(log n).
    # Total: O(n log n) which for n=1e6 is about 20e6 operations, should be fine in 2 seconds in Python? Maybe tight.
    #
    # Let's try with a Fenwick tree approach.
    
    # Fenwick tree (Binary Indexed Tree) for counting alive students
    size = n
    tree = [0] * (size + 1)
    
    def update(i, delta):
        while i <= size:
            tree[i] += delta
            i += i & (-i)
    
    def query(i):
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & (-i)
        return s
    
    # Initialize: all students are alive
    for i in range(1, size + 1):
        update(i, 1)
    
    # Find the k-th alive student (1-indexed k)
    def find_kth(k):
        # Binary search on the Fenwick tree
        pos = 0
        log_n = 1
        while (1 << log_n) <= size:
            log_n += 1
        for i in range(log_n - 1, -1, -1):
            next_pos = pos + (1 << i)
            if next_pos <= size and tree[next_pos] < k:
                pos = next_pos
                k -= tree[pos]
        return pos + 1
    
    alive = n
    current_pos = 0  # 0-indexed position in the circle, but we'll track it as the index after the last removed
    
    # In round k (1-indexed), we count k students starting from the next student after the last removed.
    # The last removed was at some position. The next student is the starting point.
    # We count k students, and the k-th one is removed.
    
    # Let's track the position of the last removed student.
    # Initially, no one is removed. We start counting from student 1.
    # Round 1: count 1 student starting from student 1. The 1st is student 1. Remove student 1.
    # Round 2: count 2 students starting from the next student after student 1, which is student 2.
    #   Count: student 2 (1st), student 3 (2nd). Remove student 3.
    # Round 3: count 3 students starting from next after student 3, which is student 4.
    #   Count: student 4 (1st), student 5 (2nd), student 2 (3rd, wrapping around). Remove student 2.
    # Round 4: count 4 students starting from next after student 2, which is student 4.
    #   Count: student 4 (1st), student 5 (2nd), ... wait, only 2 students left: 4 and 5.
    #   Count: student 4 (1st), student 5 (2nd), student 4 (3rd), student 5 (4th). Remove student 5.
    # Left: student 4.
    
    # So for n=5, the answer is 4. Matches the example.
    
    # Let's simulate:
    # last_removed = 0 (meaning we start from position 1)
    # For round k from 1 to n-1:
    #   We need to find the k-th alive student starting from the position after last_removed.
    #   The starting position is (last_removed % alive) + 1 in terms of the alive students' ordering? 
    #   Actually, it's easier to think in terms of the original positions.
    
    # Let me re-think. We maintain a Fenwick tree of alive students.
    # last_removed_pos: the original position of the last removed student. Initially 0.
    # For round k:
    #   The next student to start counting is the first alive student after last_removed_pos (wrapping around).
    #   We need to count k alive students starting from that student.
    #   The k-th one is removed.
    
    # To find the starting student: it's the first alive student with position > last_removed_pos, or if none, the first alive student overall.
    # Then we count k students from there (wrapping around the circle of alive students).
    
    # Let's define:
    #   start_pos = last_removed_pos
    #   We want to find the k-th alive student starting from the one after start_pos.
    #   
    #   Let total_alive = alive
    #   Let count_before = number of alive students with position <= start_pos
    #   The starting student is the (count_before + 1)-th alive student.
    #   We want the k-th student from the starting student, which is the (count_before + k)-th alive student.
    #   But if count_before + k > total_alive, we wrap around: (count_before + k - 1) % total_alive + 1
    #   Actually: the k-th student from the (count_before+1)-th is at position (count_before + k - 1) % total_alive + 1 in the alive ordering.
    #   Wait, let's be careful. If we start at the (count_before+1)-th alive student, the 1st is that student, the 2nd is the next, etc.
    #   The k-th is at alive-index: (count_before + k - 1) % total_alive + 1? No.
    #   If count_before = 0, start at 1st alive. k-th is at alive-index k.
    #   If count_before = 2, start at 3rd alive. k-th is at alive-index 2 + k. If 2+k > total_alive, wrap: (2+k-1) % total_alive + 1.
    #   So: alive_index = (count_before + k - 1) % total_alive + 1
    
    last_removed = 0
    alive = n
    
    for k in range(1, n):
        # Find count of alive students with position <= last_removed
        if last_removed == 0:
            count_before = 0
        else:
            count_before = query(last_removed)
        
        total_alive = alive
        # The starting alive index is count_before + 1
        # The k-th from there is at alive index: (count_before + k - 1) % total_alive + 1
        target_alive_index = (count_before + k - 1) % total_alive + 1
        
        # Find the original position of the target_alive_index-th alive student
        pos = find_kth(target_alive_index)
        
        # Remove this student
        update(pos, -1)
        last_removed = pos
        alive -= 1
    
    # Find the last remaining student
    print(find_kth(1))

solve()
