import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

machine = Intcode(z,5)

machine.run()

print(machine.getOutputQueue()[-1])  # get the last diag code