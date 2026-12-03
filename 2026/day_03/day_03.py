f = [e[:-1] for e in list(open("input.txt"))]

f = [[e == '#' for e in l] for l in f]

def rotated(i, j):
    s = [0] * (len(f) - i)
    for k in range(0, min(j+1, len(f) - i - 1)):
        for l in range(1, min(len(f[0])-j, len(f)-i-k)):
            if f[i + k][j + l] and f[i + l][j - k] and f[i + k + l][j - k + l]:
                s[k] += 1
    return

def one_line(i, j):
    return [sum(f[i][j] and f[i+k][j+l] and f[i+l][j-k] and f[i+k+l][j-k+l] for l in range(1, min(len(f[0])-j, len(f)-i-k))) for k in range(0, min(j+1, len(f) - i - 1))]



sq = 0
sq2 = 0
res = []
for i in range(len(f)):
    for j in range(len(f[0])):
        if not f[i][j]:
            continue
        r = one_line(i,j)
        res = [sum(r[i:i+1] + res[i:i+1]) for i in range(max(len(res), len(r)))]

print(res[0], sum(res))
