# My best version
# print((f[-1] * f[-2] * f[-3], f[0] * f[1] * f[2]) if (f:=[e for e,_ in sorted({x:l.count(x) for l in [[int(e[:-1]) for e in list(open("input.txt"))]] for x in set(l)}.items(), key=lambda t: t[1])]) else '')

# with claude help
# print((lambda f: (f[-1]*f[-2]*f[-3], f[0]*f[1]*f[2]))(sorted(set(l := [int(e) for e in open("input.txt")]), key=l.count)))


print((f:=(sorted(set(l := [*map(int, open("input.txt"))]), key=l.count)))[-1]*f[-2]*f[-3], f[0]*f[1]*f[2])
