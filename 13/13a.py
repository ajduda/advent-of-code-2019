import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    code = inp.read()
    code = code.strip()

arcade = Intcode(code)

arcade.run()

outputs = arcade.getOutputQueue()

blocks = 0

i = 0
while i < len(outputs):
    x = outputs[i]
    y = outputs[i+1]
    tileID = outputs[i+2]
    if tileID == 2:
        blocks += 1
    i += 3

print(blocks)