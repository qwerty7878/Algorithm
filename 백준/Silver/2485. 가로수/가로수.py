def gcm(a, b):
    if b == 0:
        return a
    return gcm(b, a % b)

t = int(input())
tree = []

for _ in range(t):
    tree.append(int(input()))
tree.sort(reverse=True)

arr = set()
for idx in range(len(tree) - 1):
    arr.add(tree[idx] - tree[idx + 1])
li = list(arr)

gap = li[0]

for idx in range(1, len(li)):
    gap = gcm(li[idx], gap)

trees = sorted(tree, reverse=True)
answer = 0
for idx in range(len(trees) - 1):
    if (trees[idx] - trees[idx + 1]) == gap:
        continue
    else:
        tree = (trees[idx] - trees[idx + 1]) // gap
        answer += tree - 1
print(answer)
