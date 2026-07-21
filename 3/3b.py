file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()


lines = z.split('\n')

# It's an early day, so I can get away with a quick non-scalable solution where I
# maintain a set of all points visited

wire1 = {}

x = 0
y = 0
l = 0  # length of wire so far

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
        l += 1
        wire1[(x,y)] = l


smallestDelay = 999999

x = 0
y = 0
l = 0


for movement in lines[1].split(','):
    (dx,dy) = directions[movement[0]]
    length = int(movement[1:])
    for _ in range(length):
        x += dx
        y += dy
        l += 1
        if (x,y) in wire1:
            if l + wire1[(x,y)] < smallestDelay:
                smallestDelay = l + wire1[(x,y)]

print(smallestDelay)