import json
import random
from simulator import SIRSimulator
from network_manager import NetworkManager
from visualizer import Visualizer
from analytics import ExperimentAnalyzer

def load_simulation_config(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"Ошибка: Файл {file_path} не найден.")
        return None
    except json.JSONDecodeError:
        print(f"Ошибка: Некорректный формат JSON в файле {file_path}.")
        return None
    

if __name__ == "__main__":
    config = load_simulation_config('./configs/high_vac_early_config.json')
    if config is None:
        exit(1)

    N = config["N"]          
    m = config["m"]             
    I0 = config["I0"]           
    BETA = config["beta"]       
    GAMMA = config["gamma"]      
    MAX_STEPS = config["max_steps"]  
    
    VAC_STEP = config["vac_step"]          
    VAC_FRACTION = config["vac_fraction"]    


    graph = NetworkManager.generate_scale_free(N, m)

    # Без вакцинации
    random.seed(42) 
    sim_base = SIRSimulator(graph, I0, BETA, GAMMA)
    sim_base.run(MAX_STEPS)

    vis_analyzer = ExperimentAnalyzer(sim_base.history)
    vis_analyzer.print_report("Без вмешательства")

    # Случайная вакцинация
    random.seed(42)
    sim_rand = SIRSimulator(graph, I0, BETA, GAMMA)
    sim_rand.run(MAX_STEPS, vacc_step=VAC_STEP, vacc_strategy='random', vacc_fraction=VAC_FRACTION)
    
    vis_analyzer_rand = ExperimentAnalyzer(sim_rand.history)
    vis_analyzer_rand.print_report("Случайная вакцинация")


    # Вакцинация хабов
    random.seed(42)
    sim_hubs = SIRSimulator(graph, I0, BETA, GAMMA)
    sim_hubs.run(MAX_STEPS, vacc_step=VAC_STEP, vacc_strategy='hubs', vacc_fraction=VAC_FRACTION)
    
    vis_analyzer_hubs = ExperimentAnalyzer(sim_hubs.history)
    vis_analyzer_hubs.print_report("Вакцинация хабов")

    Visualizer.compare_strategies(sim_base.history, sim_rand.history, sim_hubs.history)

    print("Эпидемия завершена. Отрисовка графиков...")