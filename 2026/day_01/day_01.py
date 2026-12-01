from collections import Counter
f = [int(e[:-1]) for e in list(open("input.txt"))]

b = Counter(f)
print(b)
e = b.most_common()
res = 1
for a,_ in e[:3]:
    res *= a

res2 = 1
for b,_ in e[-3:]:
    res2 *= b

print(res, res2)
