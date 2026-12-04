from common import get_input

codes = get_input().splitlines()


def eq(s: str) -> bool:
    return len(set(s) - {'?'}) <= 1


res = 0
for code in codes:
    n = len(code)
    for i in range(1, n + 1):
        if all(eq(code[j::i]) for j in range(i)):
            res += i
            break
    else:
        raise

print(res)
