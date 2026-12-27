x, y, z = map(int, input().split())
a = x+y-z
if a < 0:
    print("Impossible")
else:
    print(a)