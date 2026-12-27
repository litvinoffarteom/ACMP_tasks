w, h, r = map(int, input().split())
print("YES" if min(w, h) >= 2*r else "NO")