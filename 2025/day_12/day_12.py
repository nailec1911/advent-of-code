# f = [e[:-1] for e in list(open("input.txt"))]

f = """0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
"""
# f = open("input.txt").read()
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


sum = 0
for x,y, quant in regions:
    size = x * y
    size_boxes = 0
    for i, q in enumerate(quant):
        size_boxes += shapes[i][0] * q
    if size_boxes > size:
        sum += 1
        continue
    # print(size, size_boxes)
print(len(regions) - sum)
