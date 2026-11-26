n = int(input())

res_array = [0 for _ in range(n)]
visited = [False for _ in range(n)]
def Try(k):
    if k == n:
        print(" ".join(str(x) for x in res_array))
    else:
        for i in range(n):
            if not visited[i]:
                visited[i] = True
                res_array[k] = i + 1
                Try(k + 1)
                visited[i] = False

Try(0)
