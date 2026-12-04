n, m = map(int, input().split())

board = []

for _ in range(n):
    board.append(input())

answer = 1000000
for i in range(n - 7):
    for j in range(m - 7):
        bcnt = 0
        wcnt = 0
        for x in range(i, i + 8):
            for y in range(j, j + 8):
            #     print(board[x][y], end='')
            # print()
                if (x + y) % 2 == 0:
                    if board[x][y] != 'B':
                        bcnt += 1
                    else:
                        wcnt += 1
                else:
                    if board[x][y] != 'W':
                        bcnt += 1
                    else:
                        wcnt += 1
        answer = min(answer, min(wcnt, bcnt))
print(answer)