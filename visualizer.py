import matplotlib.pyplot as plt
from datetime import datetime
import networkx as nx
import matplotlib.patches as mpatches

class Visualizer:
    @staticmethod
    def compare_strategies(base_hist, rand_hist, hubs_hist):
        plt.figure(figsize=(12, 6))
        
        plt.plot(base_hist['I'], label='Без вмешательства', color='red', linewidth=2)
        plt.plot(rand_hist['I'], label='Случайная вакцинация', color='blue', linewidth=2)
        plt.plot(hubs_hist['I'], label='Вакцинация хабов', color='green', linewidth=2)
        
        plt.title('Сравнение стратегий сдерживания эпидемии')
        plt.xlabel('Шаги времени')
        plt.ylabel('Количество инфицированных')
        plt.grid(True)
        plt.legend()

        plt.savefig(f'results/{datetime.now().strftime("%Y%m%d_%H%M")}.png')
        plt.close()
    
    @staticmethod
    def visualize(base_hist):
        plt.figure(figsize=(12, 6))
        
        plt.plot(base_hist['I'], color='red', linewidth=2)
        plt.plot(base_hist['S'], color='blue', linewidth=2)
        plt.plot(base_hist['R'], color='green', linewidth=2)
        
        plt.title('Визулизация эпидемии')
        plt.xlabel('Шаги времени')
        plt.ylabel('Количество инфицированных')
        plt.grid(True)

        plt.savefig(f'results/wo_vaccination_{datetime.now().strftime("%Y%m%d_%H%M")}.png')
        plt.close()
    
    @staticmethod
    def draw_network_map(graph, states, title="Состояние сети"):
        """
        Строит граф сети, раскрашивая узлы в зависимости от их SIR-статуса.
        graph: объект nx.Graph
        states: словарь состояний {node_id: 'S'/'I'/'R'}
        """
        plt.figure(figsize=(12, 8))
        plt.title(title, fontsize=14)

        color_map = {'S': '#3498db', 'I': '#e74c3c', 'R': '#2ecc71'}
        node_colors = [color_map[states[node]] for node in graph.nodes()]

        degrees = dict(graph.degree())
        node_sizes = [v * 10 + 20 for v in degrees.values()]

        pos = nx.spring_layout(graph, k=0.15, iterations=20, seed=42)

        nx.draw_networkx_edges(graph, pos, alpha=0.2, edge_color='gray')
        
        nx.draw_networkx_nodes(graph, pos, 
                               node_color=node_colors, 
                               node_size=node_sizes, 
                               alpha=0.9, 
                               edgecolors='white')

        legend_S = mpatches.Patch(color='#3498db', label='Восприимчивые (S)')
        legend_I = mpatches.Patch(color='#e74c3c', label='Инфицированные (I)')
        legend_R = mpatches.Patch(color='#2ecc71', label='Вакцинированные/Выздоровевшие (R)')
        plt.legend(handles=[legend_S, legend_I, legend_R], loc='upper right')

        plt.axis('off')
        plt.tight_layout()
        plt.savefig(f'results/graphs/graph_{datetime.now().strftime("%Y%m%d_%H%M")}.png')
        plt.close()