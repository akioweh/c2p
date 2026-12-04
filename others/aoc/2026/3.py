from common import get_input

s = get_input()
g = s.splitlines()

M = len(g)
N = len(g[0])

res = 0
for i in range(M - 1):
    for j in range(N - 1):
        if g[i][j] == '.':
            continue
        for ln in range(1, min(M - i, N - j)):
            if g[i + ln][j + ln] == '.' or g[i + ln][j] == '.' or g[i][j + ln] == '.':
                continue
            res += 1

print(res)
