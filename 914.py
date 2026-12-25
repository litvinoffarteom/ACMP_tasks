def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

def scale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0]
    )

def get_center2(corner, vectors):
    res = scale(corner, 2)
    for v in vectors:
        res = add(res, v)
    return res


lines = [list(map(int, input().split())) for _ in range(8)]

c1 = tuple(lines[0])
v1 = [tuple(lines[1]), tuple(lines[2]), tuple(lines[3])]
c2 = tuple(lines[4])
v2 = [tuple(lines[5]), tuple(lines[6]), tuple(lines[7])]
m1 = get_center2(c1, v1)
m2 = get_center2(c2, v2)
d = sub(m2, m1)
axes = list(v1) + list(v2)
for a in v1:
    for b in v2:
        c = cross(a, b)
        if c != (0, 0, 0):
            axes.append(c)
for axis in axes:
    dist = abs(dot(d, axis))
    r1 = sum(abs(dot(v, axis)) for v in v1)
    r2 = sum(abs(dot(v, axis)) for v in v2)
    if dist > r1 + r2:
        print("NO")
        exit(0)
print("YES")
