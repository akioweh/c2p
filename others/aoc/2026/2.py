from common import get_input

THING = 'roygbv'
N = len(THING)

s = get_input()

res = 0
cur = 0

for c in s:
    n = THING.index(c)
    d = ((n - cur) % N) or N
    cur = n
    res += d

print(res)
