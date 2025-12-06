import networkx as nx
import heapq

# Відтворення графа з HW_1.py
G = nx.Graph()
people = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Helen', 'Ivan', 'Jack']
G.add_nodes_from(people)

# Додавання ребер з вагами (випадкові ваги для демонстрації)
friendships = [
    ('Alice', 'Bob', 3),
    ('Alice', 'Charlie', 5),
    ('Bob', 'Charlie', 2),
    ('Bob', 'David', 4),
    ('Charlie', 'Eve', 6),
    ('David', 'Eve', 1),
    ('David', 'Frank', 7),
    ('Eve', 'Grace', 3),
    ('Frank', 'Grace', 2),
    ('Grace', 'Helen', 4),
    ('Helen', 'Ivan', 5),
    ('Ivan', 'Jack', 3),
    ('Jack', 'Alice', 2)
]
G.add_weighted_edges_from(friendships)

# Реалізація алгоритму Дейкстри для однієї пари
def dijkstra(graph, start, end):
    queue = [(0, start, [])]
    visited = set()
    while queue:
        (cost, node, path) = heapq.heappop(queue)
        if node not in visited:
            visited.add(node)
            path = path + [node]
            if node == end:
                return cost, path
            for neighbor, data in graph[node].items():
                if neighbor not in visited:
                    heapq.heappush(queue, (cost + data['weight'], neighbor, path))
    return float('inf'), []

# Знаходження найкоротших шляхів між усіма вершинами
nodes = list(G.nodes())
for start in nodes:
    for end in nodes:
        if start != end:
            cost, path = dijkstra(G, start, end)
            print(f"Найкоротший шлях від {start} до {end}: {path} (вартість: {cost})")
        else:
            print(f"Найкоротший шлях від {start} до {start}: [{start}] (вартість: 0)")
