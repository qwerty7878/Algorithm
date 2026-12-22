import sys

input = sys.stdin.readline

h, w, m, n = map(int, input().split())
row = (h + m) // (m + 1)
col = (w + n) // (n + 1)
print(row * col)