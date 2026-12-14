import sys

input = sys.stdin.readline

def digitSum(s):
    total = 0

    for c in s:
        if c.isdigit():
            total += int(c)
    return total

n = int(input())
array = []

for _ in range(n):
    array.append(input().strip())

s_arr  = sorted(array, key= lambda x: (len(x), digitSum(x), x))
print('\n'.join(map(str, s_arr)))