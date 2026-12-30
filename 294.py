k1, l1, m1 = map(int, input().split())
k2, l2, m2 = map(int, input().split())
b = k1*(100-l1)/100
g = k2*(100-l2)/100
m = min(b, g)
print(int((k1-m)*m1 + (k2-m)*m2))