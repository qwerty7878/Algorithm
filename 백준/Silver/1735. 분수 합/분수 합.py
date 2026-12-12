def gcm(a, b):
    if b == 0:
        return a
    return gcm(b, a % b)

a, b = map(int, input().split())
c, d = map(int, input().split())

up = (a * d) + (c * b)
down = b * d
print(up // gcm(up, down), down // gcm(up, down))