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
    repeat = False
    for j in range(len(s)-1):
        if s[j] > s[j+1]:
            increasing = False
            break
        if s[j] == s[j+1]:
            repeat = True
    if increasing and repeat:
        ans += 1

print(ans)