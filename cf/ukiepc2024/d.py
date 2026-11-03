from sys import stdin, stdout

srdl = stdin.readline
swrt = stdout.write


def read_int():
    return int(srdl())


def read_floats():
    return map(float, srdl().split())


def solve():
    pitch, roll, yaw = read_floats()
    # p = e - w
    # r = n - s
    # y = n + e + s + w
    e = pitch / 2
    w = -e
    n = roll / 2
    s = -n

    # y = 2 * dl + 4 * dr
    # abs(dl) <= abs(abs(e) - abs(n))

    max_dl = abs(abs(e) - abs(n))
    dl = yaw / 2
    if abs(dl) > max_dl:
        dl = min(max_dl, max(-max_dl, dl))
    dr = (yaw - dl * 2) / 4
    if abs(n) < abs(e):
        n += dl
        s += dl
    else:
        e += dl
        w += dl
    n += dr
    s += dr
    e += dr
    w += dr
    swrt(f'{n} {e} {s} {w}\n')


for _ in range(read_int()):
    solve()
