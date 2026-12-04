from common import get_input

s = get_input()
g = s.splitlines()

M = len(g)
N = len(g[0])


def f(i: int, j: int, offset: int, box_sz: int) -> bool:
    if (
        g[i][j + offset] == '.'
        or g[i + box_sz][j + box_sz - offset] == '.'
        or g[i + box_sz - offset][j] == '.'
        or g[i + offset][j + box_sz] == '.'
    ):
        return False
    return True


res = 0
for i in range(M - 1):
    for j in range(N - 1):
        for sml_ln in range(min(M - i, N - j) - 1):
            for big_ln in range(sml_ln + 1, min(M - i, N - j)):
                res += f(i, j, sml_ln, big_ln)

print(res)
