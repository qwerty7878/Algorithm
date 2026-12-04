import sys

input = sys.stdin.readline

n = int(input())
arr = set()
for _ in range(n):
    arr.add(int(input()))

for num in sorted(arr):
    print(num)