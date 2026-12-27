a, b, c, t = map(int, input().split())
print(min(a, t)*b + max(0, t-a)*c)