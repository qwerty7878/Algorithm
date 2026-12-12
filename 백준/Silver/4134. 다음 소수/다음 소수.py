def calc(num):
    while not isPrime(num):
        num += 1
    return num

def isPrime(num):
    if num < 2:
        return False
    
    for div in range(2, int(num ** 0.5) + 1):
        if num % div == 0:
            return False
    return True

for _ in range(int(input())):
    print(calc(int(input())))