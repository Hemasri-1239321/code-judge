import sys

def main():
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    b = int(data[1])
    
    cuts = []
    idx = 2
    for _ in range(n):
        s = int(data[idx])
        e = int(data[idx + 1])
        cuts.append((s, e))
        idx += 2
    
    # Sort by start time
    cuts.sort()
    
    count = 0
    current_start = cuts[0][0]
    current_end = cuts[0][1]
    
    for i in range(1, n):
        s, e = cuts[i]
        if s <= current_end:
            # Overlapping or touching, merge
            if e > current_end:
                current_end = e
        else:
            # Check if the current joined cut is longer than b
            if current_end - current_start > b:
                count += 1
            current_start = s
            current_end = e
    
    # Check the last joined cut
    if current_end - current_start > b:
        count += 1
    
    print(count)

main()
