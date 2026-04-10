import csv
import networkx as nx

class AmbulanceGraph:
    def __init__(self):
        self.G = nx.Graph()

    def load_graph(self, file):
        with open(file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                weight = int(row['traffic'])
                self.G.add_edge(row['source'], row['destination'], weight=weight)

    def shortest_path(self, start, end, traffic_factor=1):
        for u, v, data in self.G.edges(data=True):
            data['weight'] = data['weight'] * traffic_factor

        path = nx.shortest_path(self.G, start, end, weight='weight')
        cost = nx.shortest_path_length(self.G, start, end, weight='weight')

        return path, cost