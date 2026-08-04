file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0

orbitedBy = {}

for line in z.split('\n'):
    l,r = line.split(')')
    if l in orbitedBy:
        orbitedBy[l].add(r)
    else:
        orbitedBy[l] = {r}

# Sweep outwards and count the sum of distances from the COM

dist = 0
scan = {"COM"}
while len(scan) > 0:
    nextScan = set()
    for planet in scan:
        ans += dist
        if planet in orbitedBy:
            nextScan = nextScan.union(orbitedBy[planet])
    dist += 1
    scan = nextScan

print(ans)