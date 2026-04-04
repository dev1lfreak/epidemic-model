import networkx as nx

class NetworkManager:
    @staticmethod
    def generate_scale_free(n_nodes, m_edges):
        return nx.barabasi_albert_graph(n_nodes, m_edges)