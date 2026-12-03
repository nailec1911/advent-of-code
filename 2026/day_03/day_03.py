f = [e[:-1] for e in list(open("input.txt"))]


e = [
    '#.###',
    '.##.#',
    '##.##',
    '.#.#.',
    '.##.#',
]


g = [
'#######',
'#######',
'#######',
'#######',
'#######',
'#######',
'#######',
]

h = [
'#..#..#',
'.......',
'.......',
'#..#..#',
'.......',
'.......',
'#..#..#',
]

a = [
'#.###',
'.##.#',
'##.##',
'.#.#.',
'.##.#',
]
# f=h

f = [[e == '#' for e in l] for l in f]

def rotated(i, j):
    s = []
    for k in range(0, i + len(f)):
        s.append(0)
        for l in range(1, j + len(f[0])):
            idxs = ((i, j), (i + k, j + l), (i + l, j - k), (i + k + l, j + l - k))
            a = (x < 0 or y < 0 or x >= len(f) or y >= len(f[0]) for x,y in idxs)
            if any(a):
                break
            if f[i][j] and f[i + k][j + l] and f[i + l][j - k] and f[i + k + l][j - k + l]:
                s[k] += 1
    return s


sq = 0
sq2 = 0
for i in range(len(f)):
    for j in range(len(f[0])):
        if not f[i][j]:
            continue
        r = rotated(i,j)
        sq += r[0]
        sq2 += sum(r)

print(sq, sq2)
