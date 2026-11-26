import sys
import heapq

INF = 10**18

def dijkstra(start, adj, n):
    dist = [INF] * (n + 1)
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)

        if d != dist[u]:
            continue

        for v, w in adj[u]:
            new_dist = d + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))

    return dist


def main():
    input = sys.stdin.readline

    n, m = map(int, input().split())
    adj = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))

    for start in range(1, n + 1):
        dist = dijkstra(start, adj, n)

        row = []
        for j in range(1, n + 1):
            if dist[j] == INF:
                row.append("-1")
            else:
                row.append(str(dist[j]))

        print(" ".join(row))


if __name__ == "__main__":
    main()