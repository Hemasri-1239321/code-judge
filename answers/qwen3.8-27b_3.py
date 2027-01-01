import sys

def main():
    input = sys.stdin.read
    data = input().split()
    n = int(data[0])
    minutes = list(map(int, data[1:1+n]))
    
    minutes.sort()
    
    count = 0
    i = 0
    while i < n:
        count += 1
        # Current login starts at minutes[i], covers minutes[i] to minutes[i]+59
        end = minutes[i] + 59
        # Skip all minutes that are covered by this login
        while i < n and minutes[i] <= end:
            i += 1
    
    print(count)

if __name__ == "__main__":
    main()
