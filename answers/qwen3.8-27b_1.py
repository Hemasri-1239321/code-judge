n = int(input())
total = 0
for _ in range(n):
    s = input().strip()
    b, l, d = s[0], s[1], s[2]
    if b == 'Y' and l == 'Y' and d == 'Y':
        total += 120
    else:
        if b == 'Y':
            total += 30
        if l == 'Y':
            total += 60
        if d == 'Y':
            total += 50
print(total)
