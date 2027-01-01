import sys

def main():
    data = sys.stdin.read().strip().splitlines()
    if not data:
        return
    n = int(data[0])
    count = 0
    for i in range(1, n + 1):
        hh, mm = map(int, data[i].split(':'))
        minutes = hh * 60 + mm
        if minutes > 22 * 60 or minutes < 5 * 60:
            count += 1
    print(count)

if __name__ == "__main__":
    main()
