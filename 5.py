n = int(input())
lst = [int(c) for c in input().split()]
print(*(lst1 := [c for c in lst if c % 2 != 0]))
print(*(lst2 := [c for c in lst if c % 2 == 0]))
print("YES" if len(lst2) >= len(lst1) else "NO")