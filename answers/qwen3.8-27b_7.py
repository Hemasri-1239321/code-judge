s = input().strip()
n = len(s)

# We need to find minimum presses to turn all lights off.
# Pressing switch i toggles lights at i-1, i, i+1 (within bounds).
# This is a classic problem that can be solved with DP or greedy.
# 
# Key insight: The state of room 0 after all presses depends only on press[0] and press[1].
# Actually, let's think about it differently.
# 
# Let x[i] be 1 if we press switch i, 0 otherwise.
# The final state of room i is: s[i] XOR x[i-1] XOR x[i] XOR x[i+1] = 0
# (where x[-1] and x[n] are 0)
#
# So: x[i-1] XOR x[i] XOR x[i+1] = s[i]
#
# This gives us: x[i+1] = s[i] XOR x[i-1] XOR x[i]
#
# So if we know x[0] and x[1], we can determine all subsequent x[i].
# But wait, for i=0: x[-1] XOR x[0] XOR x[1] = s[0] => 0 XOR x[0] XOR x[1] = s[0] => x[1] = s[0] XOR x[0]
# For i=1: x[0] XOR x[1] XOR x[2] = s[1] => x[2] = s[1] XOR x[0] XOR x[1]
# And so on.
#
# So actually, x[0] determines everything! Let's verify:
# x[0] = a (0 or 1)
# x[1] = s[0] XOR a
# x[2] = s[1] XOR x[0] XOR x[1] = s[1] XOR a XOR (s[0] XOR a) = s[1] XOR s[0]
# x[3] = s[2] XOR x[1] XOR x[2] = s[2] XOR (s[0] XOR a) XOR (s[1] XOR s[0]) = s[2] XOR s[1] XOR a
# 
# So we just need to try x[0] = 0 and x[0] = 1, compute all x[i], check if the last condition holds,
# and count the number of 1s in x.
#
# The last condition: for i = n-1: x[n-2] XOR x[n-1] XOR x[n] = s[n-1], where x[n] = 0
# So: x[n-2] XOR x[n-1] = s[n-1]

def solve_with_start(a):
    # a = x[0]
    x = [0] * n
    x[0] = a
    if n >= 2:
        x[1] = int(s[0]) ^ a
    for i in range(1, n - 1):
        x[i + 1] = int(s[i]) ^ x[i - 1] ^ x[i]
    # Check last condition
    if n == 1:
        # Only room 0: x[0] must satisfy x[0] = s[0] (since x[-1]=0, x[1]=0)
        # Actually for n=1: 0 XOR x[0] XOR 0 = s[0] => x[0] = s[0]
        if x[0] != int(s[0]):
            return None
    else:
        # Check: x[n-2] XOR x[n-1] = s[n-1]
        if (x[n - 2] ^ x[n - 1]) != int(s[n - 1]):
            return None
    return sum(x)

ans0 = solve_with_start(0)
ans1 = solve_with_start(1)

candidates = []
if ans0 is not None:
    candidates.append(ans0)
if ans1 is not None:
    candidates.append(ans1)

if not candidates:
    print(-1)
else:
    print(min(candidates))
