import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    code = inp.read()
    code = code.strip()

painter = Intcode(code)

# Start on the only white panel
white = {(0,0)}

x = 0
y = 0
d = 0  # 0 is north facing, 1 is east, 2 is south, 3 is west
directions = [(0,1),(1,0),(0,-1),(-1,0)]

while not painter.isHalted():
    if (x,y) in white:
        painter.addInputs(1)
    else:
        painter.addInputs(0)
    painter.run()
    color = painter.getNextOutput()
    turn = painter.getNextOutput()
    if color == 1:
        white.add((x,y))
    elif color == 0 and (x,y) in white:
        white.remove((x,y))
    if turn == 1:
        d += 1
    else:
        d -= 1
    d %= 4
    (dx,dy) = directions[d]
    x += dx
    y += dy

# get the range of tiles for printing
minX = 9999999999
maxX = -9999999999
minY = 9999999999
maxY = -9999999999

for (x,y) in white:
    if x < minX:
        minX = x
    if x > maxX:
        maxX = x
    if y < minY:
        minY = y
    if y > maxY:
        maxY = y

for y in range(maxY,minY-1,-1):  # Print from top to bottom
    line = ""
    for x in range(minX-1,maxX+2):
        if (x,y) in white:
            line += '**'
        else:
            line += '  '
    print(line)