# This oneline solution doesn't use the same method as I initially did.
# For the pattern research part I'm usings sets of slice instead of loops

print((f:=[*(lines := open("input.txt").read().splitlines()), ''.join(lines)], sum((r:=[next(s for s in range(1, len(l) + 1) if all(len(set(c)-{'?'}) < 2 for c in [l[i::s] for i in range(s)])) for l in f])[:-1]))[1], r[-1])

exit()



# Cleaner and faster way to do this
# (my original solution) :

f = [e[:-1] for e in list(open("input.txt"))]
f.append(''.join(f))


def rpat(l, pat: str):
    for i,c in enumerate(l[len(pat):]):
        if pat[i % len(pat)] == '?' and c != '?':
            pat[i % len(pat)] = c
        if c != '?' and pat[i % len(pat)] != c:
            return False
    return True


# Sets method, using a size (patter lenght to test) instead of pattern as the second parameter:
def rpat_sets(l, s: int):
    return all(len(set(c)-{'?'}) < 2 for c in [l[i::s] for i in range(s)])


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
