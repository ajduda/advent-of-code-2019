import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

machine = Intcode(z,1)

machine.run()

print(machine.getNextOutput())