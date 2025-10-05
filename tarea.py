import networkx as nx
import matplotlib.pyplot as plt

# Creacion del grafo
G = nx.DiGraph()

# Nodos
G.add_node(1, label="Nodo 1\n(main)")
G.add_node(2, label="Nodo 2\n(rama 2)")
G.add_node(3, label="Nodo 3\n(rama 2)")
G.add_node(4, label="Nodo 4\n(main)")
G.add_node(5, label="Nodo 5\n(rama 3)")
G.add_node(8, label="Nodo 6\n(rama 3)")

# Agregar conexión 
G.add_edge(1, 2)
G.add_edge(2, 3)
G.add_edge(1, 4)
G.add_edge(3, 4)
G.add_edge(4, 5)
G.add_edge(5, 8)

# Ubicacion de los nodos
pos = {1: (0, 0), 2: (1, 1), 3: (2, 1), 4: (3, 0), 5: (4, 2), 8: (5, 2)}

# Dibujar nodos
nx.draw(G, pos, with_labels=False, node_size=2000, node_color=["limegreen", "gold","gold","limegreen", "gold","gold"], arrows=True)

# Dibujar etiquetas personalizadas
labels = nx.get_node_attributes(G, 'label')
nx.draw_networkx_labels(G, pos, labels, font_size=10, font_weight="bold")

# Título
plt.title("Commits ", fontsize=12)
plt.show()
