nodes, edges = map(int, input().split())
adj = [[] for _ in range(nodes + 1)]
visited = [0 for _ in range(nodes + 1)]

for _ in range(edges):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

for adj_list in adj:
    adj_list.sort()

queue = [1]
bfs_path = []
while queue:
    node = queue.pop(0)
    if not visited[node]:
        visited[node] = 1
        bfs_path.append(node)
        for adj_node in adj[node]:
            queue.append(adj_node)

    if queue == []:
        for node in range(1, nodes + 1):
            if visited[node] == 0:
                queue.append(node)
                break


print(' '.join(str(x) for x in bfs_path))