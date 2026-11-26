def main():
    n = int(input().strip())
    array = list(map(int, input().split()))

    results = []

    if input().strip() != "*":
        return

    while True:
        query = input().split()

        if not query:
            continue

        command = query[0]

        if command == "***":
            break

        elif command == "find-max":
            results.append(max(array))

        elif command == "find-min":
            results.append(min(array))

        elif command == "sum":
            results.append(sum(array))

        elif command == "find-max-segment":
            if len(query) == 3:
                left = int(query[1]) - 1
                right = int(query[2])
                results.append(max(array[left:right]))

    for result in results:
        print(result)


if __name__ == "__main__":
    main()
