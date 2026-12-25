n, k = map(int, input().split())
s = input()
for i in range(n-k):
    if s[i:i + k] in s[i + 1:]:
        print("YES")
        exit(0)
print("NO")

