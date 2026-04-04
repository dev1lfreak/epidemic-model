import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

class ExperimentAnalyzer:
    
    def __init__(self, history):
        self.history = history
        self.S = np.array(history['S'])
        self.I = np.array(history['I'])
        self.R = np.array(history['R'])
        self.steps = np.arange(len(self.I))

    def analyze(self):
        peak_value = int(np.max(self.I))
        peak_step = int(np.argmax(self.I))

        inf_speeds = np.diff(self.S) * -1 
        rec_speeds = np.diff(self.R)

        stats = {
            "peak_step": peak_step,
            "peak_value": peak_value,
            "inf_speeds": inf_speeds,
            "rec_speeds": rec_speeds,
            "avg_inf_before": np.mean(inf_speeds[:peak_step]) if peak_step > 0 else 0,
            "avg_inf_after": np.mean(inf_speeds[peak_step:]) if peak_step < len(inf_speeds) else 0,
            "avg_rec_before": np.mean(rec_speeds[:peak_step]) if peak_step > 0 else 0,
            "avg_rec_after": np.mean(rec_speeds[peak_step:]) if peak_step < len(rec_speeds) else 0
        }
        return stats

    def plot_rates(self, strategy_name="Базовый сценарий", strategy="base"):
        stats = self.analyze()
        
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        plt.plot(range(len(stats['inf_speeds'])), stats['inf_speeds'], 
                 color='#e74c3c', lw=2, label='Скорость заражения (dS/dt)')
        plt.axvline(x=stats['peak_step'], color='black', linestyle='--', alpha=0.5, label='Пик I')
        plt.title(f'{strategy_name}: Динамика заражения')
        plt.xlabel('Шаг времени')
        plt.ylabel('Новых случаев за шаг')
        plt.grid(True, alpha=0.3)
        plt.legend()

        plt.subplot(1, 2, 2)
        plt.plot(range(len(stats['rec_speeds'])), stats['rec_speeds'], 
                 color='#2ecc71', lw=2, label='Скорость выздоровления (dR/dt)')
        plt.axvline(x=stats['peak_step'], color='black', linestyle='--', alpha=0.5, label='Пик I')
        plt.title(f'{strategy_name}: Динамика выздоровления')
        plt.xlabel('Шаг времени')
        plt.ylabel('Выздоровело за шаг')
        plt.grid(True, alpha=0.3)
        plt.legend()

        plt.tight_layout()
        plt.savefig(f'results/speeds/speed_{strategy}_{datetime.now().strftime("%Y%m%d_%H%M")}.png')
        plt.close()

    def print_report(self, strategy_name="Сценарий"):
        s = self.analyze()
        print(f"\n--- Отчет [{strategy_name}] ---")
        print(f"Максимум зараженных: {s['peak_value']} на шаге {s['peak_step']}")
        print(f"Скорость заражения: до пика {s['avg_inf_before']:.2f}, после {s['avg_inf_after']:.2f}")
        print(f"Скорость выздоровления: до пика {s['avg_rec_before']:.2f}, после {s['avg_rec_after']:.2f}")