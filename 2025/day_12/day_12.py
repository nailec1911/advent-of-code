# we can consider that all the shapes have 7 #, we just have to check the number of
# shapes and size of each regions

print(sum(map(lambda l: int(l[:2])*int(l[3:5])>sum(map(int, l[6:].split()))*7, list(open("input.txt"))[30:])))

exit()
# So under is the first way I did it, lots of parsing because I was expecting a hard solution
# Turns out just counting the total size is enough ... thats a thing that can be golfed

f = open("input.txt").read()
f = f.split('\n\n')

regions = [e.split(': ') for e in f[-1].split('\n')[:-1]]
for i, (dim, quant) in enumerate(regions):
    x,y = dim.split('x')
    x,y = int(x), int(y)
    quant = [int(e) for e in quant.split(' ')]
    # print(x,y,quant)
    regions[i] = [x,y, quant]

# print(regions)
shapes = [e.split(":\n") for e in f[:-1]]
for i, (idx, box) in enumerate(shapes):
    box = box.split("\n")
    size = sum(e.count("#") for e in box)
    shapes[i] = [size, box]


res = 0
for x,y, quant in regions:
    size = x * y
    size_boxes = 0
    for i, q in enumerate(quant):
        size_boxes += shapes[i][0] * q
    if size_boxes > size:
        res += 1
        continue
    # print(size, size_boxes)
print(len(regions) - res)
