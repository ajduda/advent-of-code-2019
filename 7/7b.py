import sys
sys.path.append("../Intcode")

from intcode import Intcode

file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0

for line in z.split('\n'):
    code = line

# If I didn't restrict myself to no imports, the Enumerate Library would serve me well
# Length will always be 5 for this problem but might as well write this to be generic
# This returns a unique ordering of [0-length] for each value of seed from 0 to length!-1
def permute(seed,length=5):
    baselist = []
    for i in range(length):
        baselist.append(i)
    
    ret = []
    while len(baselist) > 0:
        idx = seed % len(baselist)
        seed //= len(baselist)
        ret.append(baselist.pop(idx))
    return ret


maxThrust = 0
for seed in range(120):
    permutation = permute(seed)
    machines = []
    for i in range(5):
        machines.append(Intcode(code,permutation[i]+5))

    value = 0    
    i = 0
    while not machines[i].isHalted():
        machines[i].addInputs(value)
        machines[i].run()
        value = machines[i].getNextOutput()
        i += 1
        i %= 5
    
    if value > maxThrust:
        maxThrust = value

print(maxThrust)