a, b = 0, 0
for i in range(4):
    n, m = map(int, input().split())
    a += n
    b += m
if a > b:
    print (1)
elif b > a:
    print(2)
else:
    print("DRAW")