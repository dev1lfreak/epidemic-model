import networkx as nx
import matplotlib.pyplot as plt
import random

from visualizer import Visualizer

class SIRSimulator:
    def __init__(self, graph, initial_infected, beta, gamma):
        self.graph = graph
        self.N = len(graph.nodes)
        self.beta = beta
        self.gamma = gamma
        
        self.states = {node: 'S' for node in self.graph.nodes()}
        
        initial_nodes = random.sample(list(self.graph.nodes()), initial_infected)
        for node in initial_nodes:
            self.states[node] = 'I'
            
        self.history = {
            'S': [self.N - initial_infected],
            'I': [initial_infected],
            'R': [0]
        }

    def step(self):
        new_infected = set()
        new_recovered = set()
        
        infected_nodes = [n for n, s in self.states.items() if s == 'I']
        
        for node in infected_nodes:
            for neighbor in self.graph.neighbors(node):
                if self.states[neighbor] == 'S':
                    if random.random() < self.beta:
                        new_infected.add(neighbor)
                        
            if random.random() < self.gamma:
                new_recovered.add(node)
                
        for node in new_infected:
            self.states[node] = 'I'
        for node in new_recovered:
            self.states[node] = 'R'
            
        s_count = list(self.states.values()).count('S')
        i_count = list(self.states.values()).count('I')
        r_count = list(self.states.values()).count('R')
        
        self.history['S'].append(s_count)
        self.history['I'].append(i_count)
        self.history['R'].append(r_count)

    def vaccinate(self, strategy, fraction):
        susceptible_nodes = [n for n, s in self.states.items() if s == 'S']
        num_to_vaccinate = int(self.N * fraction)
        num_to_vaccinate = min(num_to_vaccinate, len(susceptible_nodes))
        
        if num_to_vaccinate == 0:
            return

        nodes_to_vaccinate = []
        
        if strategy == 'random':
            nodes_to_vaccinate = random.sample(susceptible_nodes, num_to_vaccinate)
            
        elif strategy == 'hubs':
            susceptible_degrees = [(node, self.graph.degree(node)) for node in susceptible_nodes]
            susceptible_degrees.sort(key=lambda x: x[1], reverse=True)
            nodes_to_vaccinate = [node for node, degree in susceptible_degrees[:num_to_vaccinate]]

        for node in nodes_to_vaccinate:
            self.states[node] = 'R'
            
        self.history['S'][-1] -= len(nodes_to_vaccinate)
        self.history['R'][-1] += len(nodes_to_vaccinate)

    def run(self, max_steps, vacc_step=14, vacc_strategy=None, vacc_fraction=0.0):
        for t in range(1, max_steps + 1):
            self.step()
            
            if t == vacc_step and vacc_strategy:
                self.vaccinate(vacc_strategy, vacc_fraction)
                
            if self.history['I'][-1] == 0:
                break

