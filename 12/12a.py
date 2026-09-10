file,steps = 'test.txt',100
file,steps = 'input.txt',1000

with open(file) as inp:
    z = inp.read()
    z = z.strip()

positions = []
velocities = []

for line in z.split('\n'):
    positions.append([])

    x,y,z = line.split(', ')
    px = int(x[3:])
    py = int(y[2:])
    pz = int(z[2:-1])
    
    positions[-1].append(px)
    positions[-1].append(py)
    positions[-1].append(pz)
    velocities.append([0,0,0])

for _ in range(steps):
    # apply gravity to every pair of moons
    for i in range(len(positions)):
        for j in range(i+1,len(positions)):
            for axis in range(3):
                if positions[i][axis] > positions[j][axis]:
                    velocities[i][axis] -= 1
                    velocities[j][axis] += 1
                elif positions[i][axis] < positions[j][axis]:
                    velocities[i][axis] += 1
                    velocities[j][axis] -= 1

    #apply velocity to the positions
    for i in range(len(positions)):
        for axis in range(3):
            positions[i][axis] += velocities[i][axis]
    

ans = 0
for i in range(len(positions)):
    potential = 0
    kinetic = 0
    for axis in range(3):
        potential += abs(positions[i][axis])
        kinetic += abs(velocities[i][axis])
    ans += potential * kinetic

print(ans)