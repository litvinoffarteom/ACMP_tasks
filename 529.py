x1, y1, x2, y2 = map(int, input().split())
print(round(((x1-x2)**2 + (y1-y2)**2)**(1/2), 5))