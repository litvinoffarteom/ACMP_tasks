import math
l, w, h = map(int, input().split())
s = l*h*2 + w*h*2
print(math.ceil(s/16))