a, b = map(int, input().split())
r = round((a * b)**(1/2))
print(r if r ** 2 == a * b else 0)