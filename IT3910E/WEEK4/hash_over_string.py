n, m = map(int, input().split())
for _ in range(n):
    string = input()
    length = len(string)
    sum = 0

    for i in range(length):
        sum += ord(string[i]) * (256 ** (length - i - 1))
    
    print(sum % m)