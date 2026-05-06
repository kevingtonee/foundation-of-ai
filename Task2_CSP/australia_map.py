import networkx as nx
import matplotlib.pyplot as plt

regions = ['WA', 'NT', 'SA', 'Q', 'NSW']
colors = ['Blue', 'Red', 'Green']

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q']
}

assignment = {}

def solve():
    if len(assignment) == len(regions):
        return True
    
    for region in regions:
        if region not in assignment:
            for color in colors:
                # Check if valid
                valid = True
                for neighbor in neighbors[region]:
                    if neighbor in assignment and assignment[neighbor] == color:
                        valid = False
                        break
                
                if valid:
                    assignment[region] = color
                    if solve():
                        return True
                    del assignment[region]
            return False




if solve():
    
    for region in regions:
        print(f"  {region}: {assignment[region]}")
    
    
else:
    print("No solution found")

print("-" * 40)


# Create graph
G = nx.Graph()
G.add_nodes_from(regions)

for r in neighbors:
    for n in neighbors[r]:
        G.add_edge(r, n)

# Convert color names to matplotlib colors
color_map = []
for node in G.nodes():
    color_map.append(assignment[node].lower())

# Draw graph
plt.figure(figsize=(7,5))
pos = nx.spring_layout(G)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=color_map,
    node_size=2000,
    font_color='white',
    font_weight='bold',
    edge_color='black'
)

plt.title("Map Coloring CSP Visualization")
plt.show()