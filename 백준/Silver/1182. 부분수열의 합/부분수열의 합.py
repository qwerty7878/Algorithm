import sys
from itertools import combinations

input = sys.stdin.readline

n, s = map(int, input().split())
arr = list(map(int, input().split()))
answer = 0

for i in range(1, len(arr) + 1):
    for combi in combinations(arr, i):
        if sum(combi) == s:
            answer += 1
print(answer)