from itertools import cycle
from sys import stdin, stdout

srdl = stdin.readline
swrt = stdout.write


def read_int():
    return int(srdl())


def solve():
    period = read_int()
    schd = []
    for _ in range(period):
        s = srdl()
        if 'rest' in s:
            schd.append('\U0001f600')
        elif 'leg' in s:
            schd.append('\U0001f9bf')
        else:
            schd.append('\U0001f4aa')
    schd = cycle(schd)
    for i in range(4):
        swrt(f'{i} {"".join(next(schd) for _ in range(7))}\n')
    swrt(f'5 {"".join(next(schd) for _ in range(3))}\n')


solve()
