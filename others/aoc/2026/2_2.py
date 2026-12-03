from common import get_input
from collections import Counter

THING = 'roygbv'
N = len(THING)

s = get_input()


res = 0
skipped = 5
c = Counter(s)
c['r'] += 1


for nxt in THING[0] + THING[1:][::-1]:
    if c[nxt] == 0:
        skipped += 1
    else:
        res += 5 - skipped
        res += 6 * (c[nxt] - 1)
        skipped = 0

print(res)
