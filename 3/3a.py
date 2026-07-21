file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()


lines = z.split('\n')

# It's an early day, so I can get away with a quick non-scalable solution where I
# maintain a set of all points visited

wire1 = set()
x = 0
y = 0

directions = {}
directions["R"] = (1,0)
directions["L"] = (-1,0)
directions["U"] = (0,1)
directions["D"] = (0,-1)

for movement in lines[0].split(','):
    (dx,dy) = directions[movement[0]]
    length = int(movement[1:])
    for _ in range(length):
        x += dx
        y += dy
        wire1.add((x,y))


closestIntersection = 999999

x = 0
y = 0

for movement in lines[1].split(','):
    (dx,dy) = directions[movement[0]]
    length = int(movement[1:])
    for _ in range(length):
        x += dx
        y += dy
        if (x,y) in wire1:
            if abs(x) + abs(y) < closestIntersection:
                closestIntersection = abs(x) + abs(y)

print(closestIntersection)