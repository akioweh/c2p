from collections.abc import Iterable
from heapq import heapify, heappop, heappush
from sys import stdin, stdout

srdl = stdin.readline
swrt = stdout.write


def read_int() -> int:
    return int(srdl())


def read_ints() -> Iterable[int]:
    return map(int, srdl().split())


def solve():
    n, k, p = read_ints()

    m = read_int()
    s_i = list(read_ints())

    last_seen = [-1000000] * (k + 1)
    cnt = [0] * (k + 1)
    for i, color in enumerate(s_i):
        if i - last_seen[color] < p:
            swrt('impossible\n')
            return
        last_seen[color] = i
        cnt[color] += 1

    disabled = set(s_i[-p:])

    q: list[tuple[int, int]] = [(cnt[i], i) for i in range(1, k + 1) if i not in disabled]
    heapify(q)
    res: list[int] = s_i
    for i in range(m, n):
        if i - p >= 0:
            heappush(q, (cnt[res[i - p]], res[i - p]))
        if not q:
            swrt('impossible\n')
            return
        _, color = heappop(q)
        res.append(color)
        cnt[color] += 1

    swrt(f'{" ".join(map(str, res))}\n')


solve()
