import matplotlib.pyplot as plt
import networkx as nx



def is_safe(node, color, assignment, graph):
    for neighbor in graph[node]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtracking(assignment, graph, colors, nodes):
    if len(assignment) == len(nodes):
        return assignment

    unassigned = [n for n in nodes if n not in assignment]
    node = unassigned[0]

    for color in colors:
        if is_safe(node, color, assignment, graph):
            assignment[node] = color

            result = backtracking(assignment, graph, colors, nodes)
            if result:
                return result

            del assignment[node]

    return None




nairobi_graph = {
    "Westlands": ["Dagoretti_North", "Kibra", "Starehe"],
    "Dagoretti_North": ["Westlands", "Dagoretti_South", "Kibra"],
    "Dagoretti_South": ["Dagoretti_North", "Langata", "Kibra"],
    "Langata": ["Dagoretti_South", "Kibra", "Embakasi_West"],
    "Kibra": ["Westlands", "Dagoretti_North", "Dagoretti_South", "Langata"],

    "Roysambu": ["Kasarani", "Ruaraka"],
    "Kasarani": ["Roysambu", "Ruaraka", "Embakasi_North"],
    "Ruaraka": ["Roysambu", "Kasarani", "Starehe"],

    "Embakasi_South": ["Embakasi_Central", "Embakasi_East"],
    "Embakasi_North": ["Kasarani", "Embakasi_East"],
    "Embakasi_Central": ["Embakasi_South", "Embakasi_East", "Embakasi_West"],
    "Embakasi_East": ["Embakasi_South", "Embakasi_Central", "Embakasi_North"],
    "Embakasi_West": ["Langata", "Embakasi_Central"],

    "Makadara": ["Kamukunji", "Starehe"],
    "Kamukunji": ["Makadara", "Starehe", "Mathare"],
    "Starehe": ["Westlands", "Ruaraka", "Makadara", "Kamukunji"],
    "Mathare": ["Kamukunji"]
}

colors_nairobi = ["Red", "Green", "Blue", "Yellow"]
nodes_nairobi = list(nairobi_graph.keys())

solution_nairobi = backtracking({}, nairobi_graph, colors_nairobi, nodes_nairobi)

print("\n🇰🇪 Nairobi Sub-County Coloring Solution:")
for region, color in solution_nairobi.items():
    print(region, "→", color)

G = nx.Graph()

# Add edges
for node, neighbors in nairobi_graph.items():
    for neighbor in neighbors:
        G.add_edge(node, neighbor)

# Map colors to matplotlib-friendly format
color_map = {
    "Red": "red",
    "Green": "green",
    "Blue": "blue",
    "Yellow": "yellow"
}

node_colors = [color_map[solution_nairobi[node]] for node in G.nodes()]

# Layout for visualization
plt.figure(figsize=(12, 8))
pos = nx.spring_layout(G, seed=42)

# Drawing graph
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1500,
    font_size=8,
    edge_color="gray"
)

plt.title("Nairobi Sub-County CSP Graph Coloring")
plt.show()