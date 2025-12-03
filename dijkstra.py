import heapq
import math

def dijkstra(G, s):
    n = len(G)
    pred = [-1] * n
    dist = [math.inf] * n

    dist[s] = 0
    pq = []
    heapq.heappush(pq, (0, s))

    while pq:
        du, u = heapq.heappop(pq)
        if du != dist[u]:
            continue

        for v, w in G[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))

    return pred, dist


# Створюємо граф з 8 вершин (1..8 -> 0..7)
V = 8
G = [[] for _ in range(V)]

def add_weighted_edge(u, v, w):
    # u, v – вершини від 1 до 8, всередині зсув до 0
    G[u - 1].append((v - 1, w))

add_weighted_edge(1, 2, 4)
add_weighted_edge(1, 3, 1)
add_weighted_edge(1, 4, 6)

add_weighted_edge(2, 1, 4)
add_weighted_edge(2, 4, 8)
add_weighted_edge(2, 6, 3)

add_weighted_edge(3, 1, 1)
add_weighted_edge(3, 8, 2)

add_weighted_edge(4, 1, 6)
add_weighted_edge(4, 2, 8)
add_weighted_edge(4, 5, 3)

add_weighted_edge(5, 4, 3)
add_weighted_edge(5, 6, 9)
add_weighted_edge(5, 7, 5)

add_weighted_edge(6, 2, 3)
add_weighted_edge(6, 5, 9)
add_weighted_edge(6, 7, 7)
add_weighted_edge(6, 8, 1)

add_weighted_edge(7, 5, 5)
add_weighted_edge(7, 6, 7)
add_weighted_edge(7, 8, 7)

add_weighted_edge(8, 3, 2)
add_weighted_edge(8, 6, 1)
add_weighted_edge(8, 7, 7)

# Запускаємо алгоритм Дейкстри від вершини 1 (індекс 0)
start_vertex = 1
pred, dist = dijkstra(G, start_vertex - 1)

# Вивід результатів
print("Відстані від вершини", start_vertex)
for i in range(V):
    print(f"1 -> {i+1} = {dist[i]}")

print("\nПопередники (pred):")
for i in range(V):
    if pred[i] == -1:
        print(f"pred[{i+1}] = None")
    else:
        print(f"pred[{i+1}] = {pred[i]+1}")

