x1, y1, x2, y2, x3, y3 = map(int, input().split())
a1 = (x2-x1, y2-y1)
a2 = (x3-x1, y3-y1)
print(abs(a1[0]*a2[1]-a1[1]*a2[0])/2)