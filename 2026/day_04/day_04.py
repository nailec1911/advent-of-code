f = [e[:-1] for e in list(open("input.txt"))]

h = [
"rgbrgbrgbr",
"?rv",
"o??v???y",
"??bg?v??",
"??b?????",
"???",
]
k = [
'rro??',
'?g',
'?g???',
'??r?????',
'??g?',
'??',
'yy?v?o',
'???v',
'b?g??',
'?y??v?or',
'????r?o',
'??',
'?????',
'?r??v?r',
]

# f=k

f.append(''.join(f))

def rpat(l, pat):
    for i,c in enumerate(l[len(pat):]):
        if pat[i % len(pat)] == '?' and c != '?':
            pat[i % len(pat)] = c
        if c != '?' and pat[i % len(pat)] != c:
            return False
    return True

r = []
for _,l in enumerate(f):
    pat = []
    for j,c in enumerate(l):
        pat.append(c)
        rep = rpat(l, pat[::])
        if rep:
            r.append(len(pat))
            break

print(sum(r[:-1]), r[-1])
