import sys

input = sys.stdin.readline

n, m, k = map(int, input().split())
cls = dict()

for _ in range(n):
    name, score = input().split()
    cls[name] = int(score)

answer = 0
score = sorted(cls.values())

for _ in range(k):
    opClass = input().strip()
    answer += cls[opClass]
    score.remove(cls[opClass])

rest = m - k
minNum = sum(score[:rest])
maxNum = sum(score[len(score) - rest:])
print(minNum + answer, maxNum + answer)