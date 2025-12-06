import networkx as nx
import matplotlib.pyplot as plt

# Створення графа для моделювання соціальної мережі
G = nx.Graph()

# Додавання вузлів (людей)
people = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Helen', 'Ivan', 'Jack']
G.add_nodes_from(people)

# Додавання ребер (дружба)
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
    ('Jack', 'Alice')  # створюємо цикл
]
G.add_edges_from(friendships)

# Візуалізація графа
nx.draw(G, with_labels=True, node_color='lightblue', node_size=500, font_size=10, font_weight='bold')
plt.title('Соціальна мережа друзів')
plt.show()

# Аналіз основних характеристик
print(f"Кількість вершин: {G.number_of_nodes()}")
print(f"Кількість ребер: {G.number_of_edges()}")

degrees = dict(G.degree())
print("Ступені вершин:")
for node, degree in degrees.items():
    print(f"{node}: {degree}")

average_degree = sum(degrees.values()) / len(degrees)
print(f"Середній ступінь вершин: {average_degree:.2f}")
