dict = {}

while True:
    line = input().strip()
    if line == '*':
        break
    dict[line] = 1

while True:
    line = input().strip()
    if line == '***':
        break
    parts = line.split()
    if parts[0] == 'insert':
        if dict.get(parts[1], 0) != 0:
            print(0)
        else:
            dict[parts[1]] = 1
            print(1)
    elif parts[0] == 'find':
        print(dict.get(parts[1], 0))