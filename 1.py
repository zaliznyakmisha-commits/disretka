import sys
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

# --- Конфігурація графу ---
V = 6 # Кількість вершин у графі

graph_matrix = [
    [0, 4, 8, 0, 0, 0], # 0: Верхня-ліва
    [4, 0, 0, 0, 6, 0], # 1: Верхня-права
    [8, 0, 0, 7, 0, 1], # 2: Середня-ліва
    [0, 0, 7, 0, 3, 2], # 3: Середня-центральна
    [0, 6, 0, 3, 0, 5], # 4: Середня-права
    [0, 0, 1, 2, 5, 0] # 5: Нижня-центральна
]
graph_np = np.array(graph_matrix)

# --- Функції для Мінімального Кістякового Дерева (MST) ---

def min_key(key, mst_set):
    """Знаходить вершину з МІНІМАЛЬНОЮ вагою, яка ще не в дереві."""
    min_val = sys.maxsize
    min_index = -1
    for v in range(V):
        if key[v] < min_val and mst_set[v] == False:
            min_val = key[v]
            min_index = v
    return min_index

def find_min_mst(graph):
    """Реалізація алгоритму Пріма для МІНІМАЛЬНОГО кістяка."""
    key = [sys.maxsize] * V
    parent = [None] * V
    mst_set = [False] * V
    key[0] = 0
    parent[0] = -1
    for _ in range(V):
        u = min_key(key, mst_set)
        if u == -1: break # Граф не зв'язаний або всі вершини додано
        
        mst_set[u] = True
        for v in range(V):
            if (graph[u][v] > 0 and
                mst_set[v] == False and
                graph[u][v] < key[v]): # КЛЮЧОВА УМОВА: шукаємо МЕНШУ вагу
                
                key[v] = graph[u][v]
                parent[v] = u
    
    return parent

# --- Функції для Максимального Кістякового Дерева (MaxST) ---

def max_key(key, mst_set):
    """Знаходить вершину з МАКСИМАЛЬНОЮ вагою, яка ще не в дереві."""
    max_val = -1
    max_index = -1
    for v in range(V):
        if key[v] > max_val and mst_set[v] == False:
            max_val = key[v]
            max_index = v
    return max_index

def find_max_mst(graph):
    """Реалізація алгоритму Пріма для МАКСИМАЛЬНОГО кістяка."""
    key = [-1] * V
    parent = [None] * V
    mst_set = [False] * V
    key[0] = 0
    parent[0] = -1
    for _ in range(V):
        u = max_key(key, mst_set)
        if u == -1: break # Граф не зв'язаний або всі вершини додано
        
        mst_set[u] = True
        for v in range(V):
            if (graph[u][v] > 0 and
                mst_set[v] == False and
                graph[u][v] > key[v]): # КЛЮЧОВА УМОВА: шукаємо БІЛЬШУ вагу
                
                key[v] = graph[u][v]
                parent[v] = u
    
    return parent

# --- Функція візуалізації ---

def visualize_mst(graph_np, tree_edges, total_weight, title, filename, node_color, edge_color):
    """Візуалізує граф та виділене кістякове дерево."""
    G = nx.Graph()
    for i in range(V):
        for j in range(i + 1, V):
            if graph_np[i, j] > 0:
                G.add_edge(i, j, weight=graph_np[i, j])

    # Позиції вершин (для кращого відображення)
    pos = {
        0: (0, 2), # Верхня-ліва
        1: (2, 2), # Верхня-права
        2: (0, 1), # Середня-ліва
        3: (1, 1), # Середня-центральна
        4: (2, 1), # Середня-права
        5: (1, 0) # Нижня-центральна
    }

    plt.figure(figsize=(7, 5))
    plt.title(f"{title}. Загальна вага: {total_weight}")

    # Загальні ребра (ті, що не в дереві)
    all_edges = G.edges()
    default_edges = [edge for edge in all_edges if tuple(sorted(edge)) not in tree_edges]
    nx.draw_networkx_edges(G, pos, edgelist=default_edges, edge_color='black', style='dashed', alpha=0.5)

    # Ребра кістякового дерева
    tree_edges_tuple = [e for e in all_edges if tuple(sorted(e)) in tree_edges]
    nx.draw_networkx_edges(G, pos, edgelist=tree_edges_tuple, edge_color=edge_color, width=2)

    # Вершини
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color=node_color, linewidths=1.5, edgecolors='black')

    # Мітки вершин
    nx.draw_networkx_labels(G, pos, font_size=12, font_color='black')

    # Мітки ваг ребер
    edge_labels = {}
    for u, v, data in G.edges(data=True):
        weight = data['weight']
        edge_labels[(u, v)] = str(weight)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='green')

    plt.axis('off')
    plt.savefig(filename)
    # plt.show() # Закоментовано, щоб не відкривати вікна при генерації зображень у відповіді
    print(f"Згенеровано зображення: {filename}")


# --- Основна частина програми ---
if __name__ == "__main__":
    # 1. Знаходження MST
    min_parent = find_min_mst(graph_np)
    min_edges = []
    min_weight = 0
    for i in range(1, V):
        if min_parent[i] is not None and min_parent[i] != -1:
            weight = graph_np[i, min_parent[i]]
            min_edges.append(tuple(sorted((min_parent[i], i))))
            min_weight += weight
    
    print(f"Мінімальне кістякове дерево (MST): Ребра: {min_edges}, Загальна вага: {min_weight}")
    
    # 2. Візуалізація MST
    visualize_mst(graph_np, min_edges, min_weight, 
                  "Мінімальне кістякове дерево (MST)", 
                  "min_mst_graph.png", 
                  'skyblue', 'blue')
    
    # 3. Знаходження MaxST
    max_parent = find_max_mst(graph_np)
    max_edges = []
    max_weight = 0
    for i in range(1, V):
        if max_parent[i] is not None and max_parent[i] != -1:
            weight = graph_np[i, max_parent[i]]
            max_edges.append(tuple(sorted((max_parent[i], i))))
            max_weight += weight

    print(f"Максимальне кістякове дерево (MaxST): Ребра: {max_edges}, Загальна вага: {max_weight}")

    # 4. Візуалізація MaxST
    visualize_mst(graph_np, max_edges, max_weight,
                  "Максимальне кістякове дерево (MaxST)",
                  "max_mst_graph.png",
                  'lightcoral', 'red')