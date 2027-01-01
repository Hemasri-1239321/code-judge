n = int(input())
late_count = 0
for _ in range(n):
    time_str = input().strip()
    hh, mm = map(int, time_str.split(':'))
    # Late if after 22:00 or before 05:00
    # After 22:00 means hh > 22 or (hh == 22 and mm > 0)
    # Before 05:00 means hh < 5 or (hh == 5 and mm < 0) -> but mm can't be < 0, so just hh < 5
    # Wait, let's be precise:
    # After 22:00: (hh, mm) > (22, 0)
    # Before 05:00: (hh, mm) < (5, 0)
    if (hh, mm) > (22, 0) or (hh, mm) < (5, 0):
        late_count += 1
print(late_count)
