from sys import stdin, stdout

srdl = stdin.readline
swrt = stdout.write


def read_int():
    return int(srdl())


def read_ints():
    return map(int, srdl().split())


def solve():
    n, m = read_ints()
    for i in range(n - 1):
        r_m_ = (m - 2) // (n - 1) + (i < (m - 2) % (n - 1))
        swrt(f'1 1 {r_m_ - 1} {r_m_}\n')
    l_m = m - (n - 1)
    swrt(f'{(l_m) // 2 + 1} {l_m} 1 2\n')


solve()
