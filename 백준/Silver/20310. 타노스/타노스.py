s = list(input().strip())

ones_to_remove = s.count('1') // 2
zeros_to_remove = s.count('0') // 2

for i in range(len(s)):
    if ones_to_remove == 0:
        break
    if s[i] == '1':
        s[i] = ''
        ones_to_remove -= 1

for i in range(len(s) - 1, -1, -1):
    if zeros_to_remove == 0:
        break
    if s[i] == '0':
        s[i] = ''
        zeros_to_remove -= 1

print(''.join(s))