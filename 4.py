import heapq
import numpy as np
import random
import sys

# Встановлюємо зерно для відтворюваності довільних ваг
random.seed(42) 

# --- 1. КЛАСИ ТА АЛГОРИТМ ПРІМА ---
class Graph:
    def __init__(self, num_nodes):
        # Конструктор для ініціалізації графа
        self.adj_list = {i: [] for i in range(num_nodes)}
        self.num_nodes = num_nodes
        self.edges = {} # Словник для зберігання ваг ребер (u, v) -> weight

    def add_edge(self, u, v, weight):
        # Додавання ребра та його ваги
        self.adj_list[u].append((weight, v))
        self.adj_list[v].append((weight, u))
        self.edges[tuple(sorted((u, v)))] = weight

def prim_algorithm(graph: Graph, find_maximum=False):
    """
    Реалізує алгоритм Пріма.
    Для знаходження MaxST використовується інверсія ваг (умноження на -1)
    перед додаванням до heapq, оскільки heapq завжди знаходить мінімум.
    """
    num_nodes = graph.num_nodes
    mst_weight = 0
    mst_edges = []
    
    # key: Зберігає найкращу вагу для приєднання вузла (v) до MST
    # Для MaxST це допомагає відстежувати найбільшу вагу.
    key = {i: float('inf') for i in range(num_nodes)}
    
    # Priority Queue: (effective_weight, current_node, parent_node)
    priority_queue = []
    
    start_node = 0
    key[start_node] = 0
    
    # effective_weight: позитивна для min, негативна для max
    heapq.heappush(priority_queue, (0, start_node, -1)) 
    
    in_mst = [False] * num_nodes

    while priority_queue and len(mst_edges) < num_nodes - 1:
        effective_weight, u, p = heapq.heappop(priority_queue)
        
        if in_mst[u]:
            continue

        in_mst[u] = True
        
        if p != -1: # Якщо не корінь
            actual_weight = graph.edges[tuple(sorted((p, u)))]
            mst_edges.append((p, u, actual_weight))
            mst_weight += actual_weight

        # Оновлення сусідів
        for weight, v in graph.adj_list[u]:
            if not in_mst[v]:
                
                # Умова Пріма: якщо знайшли кращий ключ
                is_better = (find_maximum and weight > key[v]) or \
                            (not find_maximum and weight < key[v])
                
                if is_better:
                    key[v] = weight
                    
                    effective_weight_v = -weight if find_maximum else weight
                    # Додаємо вузол v до ПЧ з новим ефективним ключем та його попередником u
                    heapq.heappush(priority_queue, (effective_weight_v, v, u))
                    
    return mst_edges, mst_weight

# --- 2. ЗАПУСК ПРОГРАМИ ---

# --- ТОПОЛОГІЯ ГРАФА (9 ребер з вашого останнього малюнка) ---
new_edges_list = [
    (0, 1), (0, 3), (0, 4), 
    (1, 2), (1, 3), (1, 4),
    (2, 5), 
    (3, 4), 
    (4, 5)
]

# Створення графа з НОВИМИ довільними вагами (використовуємо random.seed(42))
new_graph = Graph(6)
print("--- Ваги початкового графа (random.seed(42)) ---")
for u, v in new_edges_list:
    weight = random.randint(1, 10) 
    new_graph.add_edge(u, v, weight)
    print(f"Ребро ({u}-{v}): Вага: {weight}")

# Знаходження Мінімального Кістякового Дерева (MST)
mst_edges, mst_weight = prim_algorithm(new_graph, find_maximum=False)

# Знаходження Максимального Кістякового Дерева (MaxST)
max_st_edges, max_st_weight = prim_algorithm(new_graph, find_maximum=True)

print("\n--- Результати ---")

## Мінімальне Кістякове Дерево (MST)
print("## Мінімальне Кістякове Дерево (MST)")
print(f"Загальна вага: **{mst_weight}**")
print("Ребра MST:")
for u, v, w in mst_edges:
    print(f"  {u} - {v} (Вага: {w})")

print("\n" + "-"*30 + "\n")

## Максимальне Кістякове Дерево (MaxST)
print("## Максимальне Кістякове Дерево (MaxST)")
print(f"Загальна вага: **{max_st_weight}**")
print("Ребра MaxST:")
for u, v, w in max_st_edges:
    print(f"  {u} - {v} (Вага: {w})")

---
Бажаєте, щоб я розрахував MST та MaxST для іншого графа або пояснив детальніше, як працює алгоритм Пріма для пошуку максимуму?