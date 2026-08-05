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

minZeroes = 9999
ans = 0

for layer in layers:
    zeroes = layer.count('0')
    if zeroes < minZeroes:
        minZeroes = zeroes
        ans = layer.count('1') * layer.count('2')

print(ans)

