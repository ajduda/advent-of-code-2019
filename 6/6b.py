file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

#for part b, don't worry about a orbits b, it's just a is connected to B and then bfs

connections = {}

for line in z.split('\n'):
    l,r = line.split(')')
    if l in connections:
        connections[l].add(r)
    else:
        connections[l] = {r}
    if r in connections:
        connections[r].add(l)
    else:
        connections[r] = {l}

# BFS from YOU to SAN

seen = set()
search = {"YOU"}

dist = 0

while "SAN" not in seen:
    nextSearch = set()
    for planet in search:
        seen.add(planet)
        for connection in connections[planet]:
            if connection not in seen:
                nextSearch.add(connection)
    search = nextSearch
    dist += 1

# My scan overcounts, since moving from YOU, to SAN don't count,
# and one more because the objective is orbiting the same body, which cuts one more
dist -= 3

print(dist)