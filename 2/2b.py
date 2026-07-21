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

for noun in range(100):
    for verb in range(100):
        code[1] = noun
        code[2] = verb
        machine = Intcode(code)
        machine.run()
        output = machine.getCode()[0]
        if output == 19690720:
            print(100 * noun + verb)
            exit()


code[1] = 12
code[2] = 2

machine = Intcode(code)
machine.run()

print(machine.getCode()[0])