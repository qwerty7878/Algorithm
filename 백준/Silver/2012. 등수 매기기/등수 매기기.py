import sys

input = sys.stdin.readline

n = int(input())
array = []

for _ in range(n):
    array.append(int(input()))

s_arr  = sorted(array)
answer = 0
for idx in range(1, len(s_arr) + 1):
    answer += abs(s_arr[idx - 1] - idx)
print(answer)