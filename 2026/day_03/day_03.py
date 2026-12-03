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
    s = [0] * (len(f) - i)
    for k in range(0, min(j+1, len(f) - i - 1)):
        for l in range(1, min(len(f[0])-j, len(f)-i-k)):
            if f[i + k][j + l] and f[i + l][j - k] and f[i + k + l][j - k + l]:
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
