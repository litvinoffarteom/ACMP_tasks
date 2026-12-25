# Шахматы

from re import fullmatch
s = input()
arr = "ABCDEFGH"
if len(s)==5 and fullmatch(r"[A-H][1-8]-[A-H][1-8]", s):
    x1, y1 = arr.index(s[0].capitalize()), int(s[1]) - 1
    x2, y2 = arr.index(s[3].capitalize()), int(s[4]) - 1
    if abs(x1 - x2)*abs(y1-y2)==2:
        print("YES")
    else:
        print("NO")
else:
    print("ERROR")
