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


res = [one_line(i,j) for i in range(len(f)) for j in range(len(f[0])) if f[i][j]]

res = [sum(l[i] for l in res if i < len(l)) for i in range(max(map(len, res)))]

print(res[0], sum(res))
