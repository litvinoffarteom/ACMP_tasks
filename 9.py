# Домашнее задание

import math
n = int(input())
lst = list(map(int, input().split()))

max_value = max(lst)
min_value = min(lst)

i1, i2 = sorted([lst.index(max_value), lst.index(min_value)])
print(sum(el for el in lst if el>0), math.prod(lst[i] for i in range(i1 + 1, i2)))
