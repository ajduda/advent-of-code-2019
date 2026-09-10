file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

positions = []

for line in z.split('\n'):
    positions.append([])

    x,y,z = line.split(', ')
    px = int(x[3:])
    py = int(y[2:])
    pz = int(z[2:-1])
    
    positions[-1].append(px)
    positions[-1].append(py)
    positions[-1].append(pz)

# Since the axis don't play with eachother at all, we can find the length of a cycle
# for the x axis, y axis, and z axis, then find the lcm of that to find the cycle of
# all the planets

axisCycles = []

for axis in range(3):
    # seen is a tuple of previously seen states, and their step index
    seen = {}
    step = 0
    axisPositions = []
    axisVelocities = []
    for i in range(len(positions)):
        axisPositions.append(positions[i][axis])
        axisVelocities.append(0)
    
    state = tuple(axisPositions) + tuple(axisVelocities)
    while state not in seen:
        seen[state] = step
        step += 1
        for i in range(len(axisPositions)):
            for j in range(i+1,len(axisPositions)):
                if axisPositions[i] > axisPositions[j]:
                    axisVelocities[i] -= 1
                    axisVelocities[j] += 1
                elif axisPositions[i] < axisPositions[j]:
                    axisVelocities[i] += 1
                    axisVelocities[j] -= 1
        
        for i in range(len(axisPositions)):
            axisPositions[i] += axisVelocities[i]
        
        state = tuple(axisPositions) + tuple(axisVelocities)


    # My solution relies on not expecting a hard breakdown from an early day AOC problem
    # For example, might enter a cycle some steps after the initial state
    # If that happens, this error below will trigger and I'll implement
    # an actual chinese remainder theorem problem, but I think it won't be the case
    # and lcm will suffice.  (from the future, this was the case)
    if seen[state] != 0:
        print("The cycle does not start from 0 and must be accounted for")
        exit()
    axisCycles.append(step)


# implementing my own LCM, I'm doing this by dividing the numbers by primes
# And by primes, I'm being lazy since it's an earlier day, I'm just checking all the numbers

ans = 1
n = 2
while axisCycles[0] > 1 or axisCycles[1] > 1 or axisCycles[2] > 1:
    dividesANumber = False
    for i in range(3):
        if axisCycles[i] % n == 0:
            dividesANumber = True
            axisCycles[i] //= n
    if dividesANumber:
        ans *= n
    else:
        n += 1  # this is lazy and will result in checking non primes,
                # but optimal code isn't strictly required for a problem :D

print(ans)