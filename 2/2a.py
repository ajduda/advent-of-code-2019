import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

#Gotta modify the code before I run the machine
code = []
for n in z.split(','):
    code.append(int(n)) 

code[1] = 12
code[2] = 2

machine = Intcode(code)
machine.run()

print(machine.getCode()[0])