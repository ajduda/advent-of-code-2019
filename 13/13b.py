# Used to visualize the board for testing, as well as playing the game manually
def printBoard(board, minX, minY, maxX, maxY, score):
    for y in range(minY,maxY+1):
        line = ""
        for x in range(minX,maxX+1):
            if (x,y) in board:
                line += board[(x,y)]
            else:
                line += '&'  # Error character that alerts me if something's wrong
        print(line)
    print(f"\nScore: {score}")


def getPixel(blockID):
    match blockID:
        case 0:
            pixel = ' '  # empty
        case 1:
            pixel = '|'  # wall
        case 2:
            pixel = 'X'  # block
        case 3:
            pixel = '-'  # paddle
        case 4:
            pixel = 'O'  # ball
        case error:
            print(f'ERROR: blockID was {error}')
            exit()
    return pixel

import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

USERCONTROLLED = False

with open(file) as inp:
    code = inp.read()
    code = code.strip()

arcade = Intcode(code)
arcade.setCodeAtIndex(0,2)

arcade.run()
blocks = arcade.getOutputQueue()

# Setup initial board
x = blocks[0]
y = blocks[1]
score = 0

minX = x
minY = y
maxX = x
maxY = y

board = {}
blocksRemaining = 0
paddleX = 0
ballX = 0

i = 0
while i < len(blocks):
    x = blocks[i]
    y = blocks[i+1]
    blockID = blocks[i+2]
    if x == -1 and y == 0:
        score = blockID
    else:
        pixel = getPixel(blockID)
        if pixel == 'X':
            blocksRemaining += 1
        board[(x,y)] = pixel
        if pixel == 'O':
            ballX = x
        if pixel == '-':
            paddleX = x
        if x < minX:
            minX = x
        if y < minY:
            minY = y
        if x > maxX:
            maxX = x
        if y > minY:
            maxY = y
    i += 3



while blocksRemaining > 0:
    if USERCONTROLLED:
        printBoard(board, minX, minY, maxX, maxY, score)
        joystick = input("-1 for left, 0 for nothing, 1 for right: ")
    else:
        if paddleX < ballX:
            joystick = 1
        elif paddleX > ballX:
            joystick = -1
        else:
            joystick = 0
    arcade.addInputs(int(joystick))
    arcade.run()
    changes = arcade.getOutputQueue()  # The intcode machine will only output the diff
    i = 0
    while i < len(changes):
        x = changes[i]
        y = changes[i+1]
        blockID = changes[i+2]
        if x == -1 and y == 0:
            score = blockID
        else:
            if board[(x,y)] == 'X':  # Was a block before change
                blocksRemaining -= 1
            pixel = getPixel(blockID)
            board[(x,y)] = pixel
            if pixel == 'O':
                ballX = x
            if pixel == '-':
                paddleX = x
        i += 3

print(score)