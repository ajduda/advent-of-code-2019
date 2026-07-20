file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0

for line in z.split('\n'):
    n = int(line)
    while n > 0:
        n //= 3
        n -= 2
        if n > 0:
            ans += n

print(ans)