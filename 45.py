# Произведение цифр

n = int(input())
if n == 0:
    print(10)
    exit(0)
if n == 1:
    print(1)
    exit(0)
s = ""
for d in range(9, 1, -1):
    while n%d==0:
        s=str(d) + s
        n//=d

if(n == 1):
    print(s)
else:
    print(-1)