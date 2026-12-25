from functools import cache

@cache
def f(n: int,k: int, c = 0):
    if n == c:
        return 1
    if c > n:
        return 0
    return sum(f(n, k, c + i) for i in range(1, k + 1))

k, n = map(int, input().split())
print(f(n, k))