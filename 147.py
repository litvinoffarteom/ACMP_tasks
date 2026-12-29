n = int(input())
def f(i, a=0, b=1):
    if i == 0:
        return 0
    if i == 1:
        return b
    return f(i-1, b, a + b)
print(f(n))