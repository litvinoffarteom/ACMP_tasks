n = int(input())
d = []
for i in range(1, int(n**(1/2))+1):
    if n % i == 0:
        d.append(i)
        d.append(n//i)
d = set(d)
print(sum(d))