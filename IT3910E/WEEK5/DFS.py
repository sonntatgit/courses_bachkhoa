nodes, edges = map(int, input().split())
adj = [[] for _ in range(nodes + 1)]
visited = [0 for _ in range(nodes + 1)]

for _ in range(edges):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

for adj_list in adj:
    adj_list.sort()


dfs_path = []
def dfs_search(node):
    visited[node] = 1
    dfs_path.append(node)
    
    for adj_node in adj[node]:
        if not visited[adj_node]:
            dfs_search(adj_node)

dfs_search(1)
print(' '.join(str(x) for x in dfs_path))