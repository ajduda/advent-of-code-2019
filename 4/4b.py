file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0

lower,upper = z.split('-')
lower = int(lower)
upper = int(upper)

for i in range(lower,upper+1):
    s = str(i)
    increasing = True
    double = False
    for j in range(len(s)-1):
        if s[j] > s[j+1]:
            increasing = False
            break
    if not increasing:
        continue
    counts = {}
    for c in s:
        if c in counts:
            counts[c] += 1
        else:
            counts[c] = 1
    if 2 in counts.values():  # check for an instance of 2 digits exactly
        ans += 1

print(ans)