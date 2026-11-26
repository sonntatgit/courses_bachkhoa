def dijkstra(start):
    dist = [inf for _ in range(nodes + 1) if i != start else 0]
    priority_queue = [(0, start)]
    while priority_queue:
        d, u = priority_queue.pop(0)
        if d != inf:
            adj_list = sorted(adj[u], key = lambda x: x[1])
    

if __name__ == "__main__":
    inf = 10**18
    nodes, edges = map(int, input().split())
    visited = [False for _ in range(nodes + 1)]
    matrix = [[10**18 for _ in range(nodes)] for _ in range(nodes)]
    adj = [[] for _ in range(nodes + 1)]
    for _ in range(edges):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))

    print(dijkstra(1))