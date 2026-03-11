import heapq
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import random

# Встановлюємо зерно для відтворюваності довільних ваг
random.seed(42) 

# --- 1. КЛАСИ ТА АЛГОРИТМ ПРІМА (як у попередній робочій версії) ---
class Graph:
    def __init__(self, num_nodes):
        self.adj_list = {i: [] for i in range(num_nodes)}
        self.num_nodes = num_nodes
        self.edges = {}

    def add_edge(self, u, v, weight):
        self.adj_list[u].append((weight, v))
        self.adj_list[v].append((weight, u))
        self.edges[tuple(sorted((u, v)))] = weight

def prim_algorithm(graph: Graph, find_maximum=False):
    num_nodes = graph.num_nodes
    mst_weight = 0
    mst_edges = []
    parent = {}
    key = {i: float('inf') for i in range(num_nodes)}
    priority_queue = []
    
    start_node = 0
    key[start_node] = 0
    heapq.heappush(priority_queue, (0, start_node, -1))
    in_mst = [False] * num_nodes

    while priority_queue and len(mst_edges) < num_nodes - 1:
        effective_weight, u, p = heapq.heappop(priority_queue)
        
        if in_mst[u]:
            continue

        in_mst[u] = True
        
        if p != -1:
            actual_weight = graph.edges[tuple(sorted((p, u)))]
            mst_edges.append((p, u, actual_weight))
            mst_weight += actual_weight

        for weight, v in graph.adj_list[u]:
            if not in_mst[v]:
                is_better = (find_maximum and weight > key[v]) or \
                            (not find_maximum and weight < key[v])
                
                if is_better:
                    key[v] = weight
                    parent[v] = u
                    effective_weight_v = -weight if find_maximum else weight
                    heapq.heappush(priority_queue, (effective_weight_v, v, u))
                    
    return mst_edges, mst_weight

# --- 2. ФУНКЦІЯ ВІЗУАЛІЗАЦІЇ ---

def draw_comparison_clean(graph: Graph, mst_results, max_st_results):
    
    mst_edges, mst_weight = mst_results
    max_st_edges, max_st_weight = max_st_results

    G = nx.Graph()
    for (u, v), weight in graph.edges.items():
        G.add_edge(u, v, weight=weight)
        
    # --- НОВІ ПОЗИЦІЇ ВУЗЛІВ ДЛЯ ВІДПОВІДНОСТІ ЗОБРАЖЕННЮ ---
    # Позиції наближені до загальної форми вашого малюнка
    pos = {
        0: (0, 1.5), 
        1: (1, 2), 
        2: (2, 1.5), 
        3: (0.5, 0), 
        4: (1.5, 0), 
        5: (2, 0.5)
    }
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 9))
    fig.suptitle("Порівняння Кістякових Дерев: Алгоритм Пріма (Нова Топологія)", fontsize=16)

    # --- Функція для малювання одного графіка ---
    def plot_graph(ax, edges_list, weight, title, edge_color):
        
        nx.draw_networkx_edges(G, pos, edge_color='lightgray', width=1, alpha=0.8, ax=ax)
        nx.draw_networkx_nodes(G, pos, node_size=700, node_color='red', ax=ax)
        nx.draw_networkx_labels(G, pos, font_color='white', ax=ax)
        
        # Ручне розміщення міток
        for (u, v), w in graph.edges.items():
            u_node, v_node = tuple(sorted((u, v)))
            x_mid = (pos[u_node][0] + pos[v_node][0]) / 2
            y_mid = (pos[u_node][1] + pos[v_node][1]) / 2
            
            # --- Спеціальні зміщення для нової топології ---
            dx, dy = 0, 0 
            if (u_node, v_node) in [(0, 1), (1, 2), (3, 4)]: dy = 0.1 # Горизонтальні/близькі до горизонтальних
            elif (u_node, v_node) in [(0, 3)]: dx, dy = -0.1, 0.1 # 0-3
            elif (u_node, v_node) in [(0, 4), (1, 3)]: dx, dy = 0.0, -0.2 # 0-4 та 1-3
            elif (u_node, v_node) in [(1, 4), (2, 5)]: dx, dy = 0.1, 0.1 # 1-4 та 2-5

            ax.text(
                x_mid + dx, y_mid + dy, 
                str(w), 
                fontsize=9, 
                color='black', 
                ha='center', va='center',
                bbox=dict(boxstyle="round,pad=0", fc="white", ec="none", alpha=0.7)
            )
            
        # Виділення ребер Кістякового Дерева
        st_list = [(u, v) for u, v, w in edges_list]
        nx.draw_networkx_edges(
            G, pos, 
            edgelist=st_list, 
            edge_color=edge_color, 
            width=3,
            ax=ax
        )
        
        ax.set_title(f"{title}\n(Загальна вага: {weight})", fontsize=12)
        ax.axis('off')

    # --- Малювання МКД та МакКД ---
    plot_graph(axes[0], mst_edges, mst_weight, "Мінімальне Кістякове Дерево (МКД)", 'blue')
    plot_graph(axes[1], max_st_edges, max_st_weight, "Максимальне Кістякове Дерево (МакКД)", 'green')

    # --- Додавання текстових результатів ---
    mst_text = "МКД Ребра:\n" + "\n".join([f"({u}-{v}) [W: {w}]" for u, v, w in mst_edges])
    max_st_text = "МакКД Ребра:\n" + "\n".join([f"({u}-{v}) [W: {w}]" for u, v, w in max_st_edges])

    fig.text(0.1, 0.02, mst_text, fontsize=10, verticalalignment='bottom', bbox=dict(boxstyle="round,pad=0.5", fc="skyblue", alpha=0.3))
    fig.text(0.55, 0.02, max_st_text, fontsize=10, verticalalignment='bottom', bbox=dict(boxstyle="round,pad=0.5", fc="lightgreen", alpha=0.3))

    plt.subplots_adjust(bottom=0.25)
    plt.show()
    
# --- 4. ЗАПУСК ПРОГРАМИ ---

# --- НОВА ТОПОЛОГІЯ ГРАФА (з вашого малюнка) ---
new_edges_list = [
    (0, 1), (0, 3), (0, 4), 
    (1, 2), (1, 3), (1, 4),
    (2, 5), 
    (3, 4), 
    (4, 5)
]

# Створення графа з НОВИМИ довільними вагами
new_graph = Graph(6)
for u, v in new_edges_list:
    # Довільна вага 1-10 для нової топології
    weight = random.randint(1, 10) 
    new_graph.add_edge(u, v, weight)

print("--- Ваги нової топології (довільні) ---")
for (u, v), w in new_graph.edges.items():
    print(f"Ребро ({u}-{v}): Вага: {w}")

# Знаходження МКД та МакКД
mst_edges, mst_weight = prim_algorithm(new_graph, find_maximum=False)
max_st_edges, max_st_weight = prim_algorithm(new_graph, find_maximum=True)

print("\n--- Результати ---")
print(f"Мінімальне кістякове дерево (MST): Вага: {mst_weight}")
print(f"Максимальне кістякове дерево (MaxST): Вага: {max_st_weight}")

# Об'єднана візуалізація
draw_comparison_clean(new_graph, (mst_edges, mst_weight), (max_st_edges, max_st_weight))