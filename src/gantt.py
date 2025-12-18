import matplotlib.pyplot as plt
import os
import datetime
from .models import ScheduleEvent

def plot_gantt(timeline, algo_name, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    fig, ax = plt.subplots(figsize=(12, 4))
    y = 0
    for event in timeline:
        ax.barh(y, event.end - event.start, left=event.start, height=0.5, label=event.pid if event.pid != "IDLE" else None)
        ax.text((event.start + event.end) / 2, y, event.pid, ha='center', va='center')
    ax.set_xlabel('Time')
    ax.set_title(f'Gantt Chart - {algo_name}')
    ax.set_yticks([])
    plt.tight_layout()
    plt.savefig(f"{output_dir}/{algo_name}_gantt_{timestamp}.png")
    plt.close()  # Close to avoid display issues

def save_gantt(timeline, algo_name, output_dir="output"):
    plot_gantt(timeline, algo_name, output_dir)