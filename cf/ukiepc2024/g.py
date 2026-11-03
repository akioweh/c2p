from collections.abc import Iterable
from itertools import accumulate
from sys import stdin, stdout

srdl = stdin.readline
swrt = stdout.write


def read_ints() -> Iterable[int]:
    return map(int, srdl().split())


def sti(c):
    return ord(c) - ord('a') + 1


def solve():
    key_rows, key_cols = read_ints()
    key = []
    for _ in range(key_rows):
        key.append(srdl().strip())

    hay_rows, hay_cols = read_ints()
    hay = []
    for _ in range(hay_rows):
        hay.append(srdl().strip())

    def do_hash(P: int, Q: int, M: int):

        P_pow = [1] * key_cols
        for i in range(1, key_cols):
            P_pow[i] = P_pow[i - 1] * P % M
        Q_pow = [1] * key_rows
        for i in range(1, key_rows):
            Q_pow[i] = Q_pow[i - 1] * Q % M
        P_inv = pow(P, -1, M)
        Q_inv = pow(Q, -1, M)

        hay_hash_rowwise = [[-1] * (hay_cols - key_cols + 1) for _ in range(hay_rows)]
        for row in range(hay_rows):
            cur = 0
            for i in range(key_cols):
                cur += sti(hay[row][i]) * P_pow[i]
                cur %= M
            hay_hash_rowwise[row][0] = cur
            for j in range(1, hay_cols - key_cols + 1):
                cur -= sti(hay[row][j - 1])
                cur *= P_inv
                cur += sti(hay[row][j + key_cols - 1]) * P_pow[key_cols - 1]
                cur %= M
                hay_hash_rowwise[row][j] = cur

        hay_hash = [[-1] * (hay_cols - key_cols + 1) for _ in range(hay_rows - key_rows + 1)]
        for col in range(hay_cols - key_cols + 1):
            cur = 0
            for i in range(key_rows):
                cur += hay_hash_rowwise[i][col] * Q_pow[i]
                cur %= M
            hay_hash[0][col] = cur
            for j in range(1, hay_rows - key_rows + 1):
                cur -= hay_hash_rowwise[j - 1][col]
                cur *= Q_inv
                cur += hay_hash_rowwise[j + key_rows - 1][col] * Q_pow[key_rows - 1]
                cur %= M
                hay_hash[j][col] = cur

        key_hash_rowwise = []
        for row in range(key_rows):
            cur = 0
            for i in range(key_cols):
                cur += sti(key[row][i]) * P_pow[i]
                cur %= M
            key_hash_rowwise.append(cur)
        key_hash = 0
        for i, v in enumerate(key_hash_rowwise):
            key_hash += v * Q_pow[i]
            key_hash %= M

        return key_hash, key_hash_rowwise, hay_hash, hay_hash_rowwise

    key_hash_A, key_hash_rowwise_A, hay_hash_A, hay_hash_rowwise_A = do_hash(31, 10_009, 1_000_000_009)
    key_hash_B, key_hash_rowwise_B, hay_hash_B, hay_hash_rowwise_B = do_hash(53, 10_007, 1_000_000_009)

    def eq(_row, _col):
        if key_hash_A != hay_hash_A[_row][_col]:
            return False
        # if key_hash_B != hay_hash_B[_row][_col]:
        #     return False
        return True

    cover_diff = [[0] * (hay_cols + 1) for _ in range(hay_rows + 1)]
    for row in range(hay_rows - key_rows + 1):
        for col in range(hay_cols - key_cols + 1):
            if not eq(row, col):
                continue
            b = row + key_rows
            r = col + key_cols
            cover_diff[row][col] += 1
            cover_diff[row][r] -= 1
            cover_diff[b][col] -= 1
            cover_diff[b][r] += 1

    cover = cover_diff
    for r in cover:
        r[:] = list(accumulate(r))
    for j in range(1, hay_rows):
        for i in range(hay_cols):
            cover[j][i] += cover[j - 1][i]

    for i in range(hay_rows):
        for j in range(hay_cols):
            if cover[i][j]:
                swrt(hay[i][j])
            else:
                swrt('.')
        swrt('\n')


solve()
