import networkx as nx

def build_graph(triples):
    G = nx.DiGraph()
    for subj, rel, obj in triples:
        G.add_edge(subj, obj, label=rel)
    return G

def visualize_graph(G):
    import matplotlib.pyplot as plt
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray')
    edge_labels = nx.get_edge_attributes(G, 'label')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.show()
