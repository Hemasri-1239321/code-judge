import sys

def main():
    data = sys.stdin.read().strip().splitlines()
    if not data:
        return
    n = int(data[0])
    total = 0
    for i in range(1, n + 1):
        line = data[i].strip()
        if line == 'YYY':
            total += 120
        else:
            cost = 0
            if line[0] == 'Y':
                cost += 30
            if line[1] == 'Y':
                cost += 60
            if line[2] == 'Y':
                cost += 50
            total += cost
    print(total)

if __name__ == "__main__":
    main()
