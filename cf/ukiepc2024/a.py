from collections import Counter
from string import ascii_lowercase
from sys import stdin, stdout

r = stdin.readline
w = stdout.write


def solve():
    a = r().strip()
    b = r().strip()
    ac = Counter(a)
    bc = Counter(b)
    c = Counter()
    for d in ascii_lowercase:
        c[d] = max(ac[d], bc[d])
    res = []
    for e, f in c.items():
        res.append(e * f)
    print(''.join(res))


solve()
