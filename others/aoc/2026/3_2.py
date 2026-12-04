from common import get_input

s = get_input()
g = s.splitlines()

M = len(g)
N = len(g[0])


res = 0
for i in range(M - 1):
    for j in range(N - 1):
        for offset in range(min(M - i, N - j) - 1):
            if g[i][j + offset] == '.':
                continue
            for box_sz in range(offset + 1, min(M - i, N - j)):
                if (
                    g[i + box_sz][j + box_sz - offset] == '.'
                    or g[i + box_sz - offset][j] == '.'
                    or g[i + offset][j + box_sz] == '.'
                ):
                    continue
                res += 1

print(res)
