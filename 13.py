a, b = input().split()
x, y = 0, 0
for i in range(4):
    if a[i]==b[i]:
        x += 1
    elif a[i] in b:
        y += 1

print(x, y)
