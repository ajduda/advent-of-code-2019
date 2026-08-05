file,width,height = 'test.txt',3,2
file,width,height = 'input.txt',25,6

with open(file) as inp:
    z = inp.read()
    z = z.strip()

layers = []
size = width * height
i = 0

for line in z.split('\n'):
    while i < len(line):
        layers.append(line[i:i+size])
        i += size


for y in range(height):
    s = ''
    for x in range(width):
        layer = 0
        idx = y * width + x
        while layers[layer][idx] == "2":
            layer += 1
        if layers[layer][idx] == '1':
            s += '*'
        else:
            s += ' '
    print(s)
