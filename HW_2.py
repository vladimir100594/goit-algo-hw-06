import networkx as nx
from collections import deque

# Відтворення графа з HW_1.py
G = nx.Graph()
people = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Helen', 'Ivan', 'Jack']
G.add_nodes_from(people)
friendships = [
    ('Alice', 'Bob'),
    ('Alice', 'Charlie'),
    ('Bob', 'Charlie'),
    ('Bob', 'David'),
    ('Charlie', 'Eve'),
    ('David', 'Eve'),
    ('David', 'Frank'),
    ('Eve', 'Grace'),
    ('Frank', 'Grace'),
    ('Grace', 'Helen'),
    ('Helen', 'Ivan'),
    ('Ivan', 'Jack'),
    ('Jack', 'Alice')
]
G.add_edges_from(friendships)

# Функція для DFS пошуку шляху
def dfs_path(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    while stack:
        (vertex, path) = stack.pop()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    return None

# Функція для BFS пошуку шляху
def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()
    while queue:
        (vertex, path) = queue.popleft()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
    return None

# Приклад використання: шлях від Alice до Frank (щоб показати різницю)
start = 'Alice'
goal = 'Frank'

dfs_result = dfs_path(G, start, goal)
bfs_result = bfs_path(G, start, goal)

print(f"DFS шлях від {start} до {goal}: {dfs_result}")
print(f"BFS шлях від {start} до {goal}: {bfs_result}")

# Порівняння
if dfs_result and bfs_result:
    print(f"Довжина DFS шляху: {len(dfs_result) - 1}")
    print(f"Довжина BFS шляху: {len(bfs_result) - 1}")
    if len(dfs_result) == len(bfs_result):
        print("Шляхи мають однакову довжину.")
    else:
        print("Шляхи мають різну довжину.")
else:
    print("Один з алгоритмів не знайшов шлях.")
