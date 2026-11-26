
def dfs_search(node, path_len, num_node, visited, adj):
    if path_len == num_node:
        if 1 in adj[node]:
            return 1
        else:
            return 0

    for adj_node in adj[node]:
        if not visited[adj_node]:

            visited[adj_node] = 1
            if dfs_search(adj_node, path_len + 1, num_node, visited, adj):
                return 1
            visited[adj_node] = 0
    
    return 0



if __name__ == "__main__":
    graph_nums = int(input())
    for _ in range(graph_nums):
        num_node, edges = map(int, input().split())
        adj = [[] for _ in range(num_node + 1)]
        visited = [0 for _ in range(num_node + 1)]

        for _ in range(edges):
            u, v = map(int, input().split())
            adj[u].append(v)
            adj[v].append(u)

        visited[1] = 1
        print(dfs_search(1, 1, num_node, visited, adj))

