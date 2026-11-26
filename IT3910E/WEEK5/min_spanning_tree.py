def find_parent(i):
    if parents[i] != i:
        parents[i] = find_parent(parents[i])
    return parents[i]

def union(u, v):
    ru = find_parent(u)
    rv = find_parent(v)
    parents[rv] = ru


if __name__ == "__main__":
    node_num, edge_num = map(int, input().split())
    edges = []
    parents = [node for node in range(node_num + 1)]
    res = 0

    for _ in range(edge_num):
        u, v, w = map(int,input().split())
        edges.append((u, v, w))

    edges.sort(key = lambda x: x[2])

    for node1, node2, weight in edges:
        if find_parent(node1) != find_parent(node2):
            union(node1, node2)
            res += weight

    print(res)