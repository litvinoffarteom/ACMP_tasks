a, b, c = map(int, input().split())
m1 = min(a, b, c)
m2 = max(a, b, c)
if m1<94 or m2>727:
    print("Error")
else:
    print(m2)