import networkx as nx
import matplotlib.pyplot as plt

grafo = nx.Graph()
grafo.add_nodes_from(["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O"])
grafo.add_edges_from([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E"), 
                      ("E", "F"), ("B", "F"), ("C", "E"), ("G", "H"), ("H", "I"), 
                      ("I", "J"), ("G", "J"), ("F", "G"), ("E", "H"), ("C", "H"), 
                      ("F", "C"), ("K", "L"), ("L", "M"), ("M", "N"), ("N", "O"), ("K", "O"),
                      ("J", "K"), ("I", "L"), ("H", "M"), ("G", "N"), ("F", "M"),
                      ("E", "N"), ("D", "J")] )


entreda =input("ingrese su estacion de entrada: ")
destino=input("ingrese su estacion de salida: ")

try:
    ruta_mas_corta = nx.shortest_path(grafo, source=entreda, target=destino)
    print("La ruta más corta desde", entreda, "hasta", destino, "es:", " -> ".join(ruta_mas_corta))
    pos = nx.spring_layout(grafo)
    nx.draw(grafo, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10, font_weight='bold', edge_color='gray')
    ruta_edges = list(zip(ruta_mas_corta, ruta_mas_corta[1:]))
    nx.draw_networkx_edges(grafo, pos, edgelist=ruta_edges, edge_color='red', width=2)
    plt.title("Grafo de Estaciones con Ruta Más Corta")
    plt.show()
except nx.NodeNotFound as e:
    print("Estación no encontrada:", e)