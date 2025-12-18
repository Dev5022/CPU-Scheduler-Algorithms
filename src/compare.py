import os
from . import scheduler
from .metrics import calculate_metrics
from .gantt import save_gantt
from .utils import print_gantt_text
from .models import OverallMetrics

def compare_all(processes, quantum=None):
    algorithms = [
        ("FCFS", scheduler.fcfs),
        ("SJF", scheduler.sjf),
        ("SRTF", scheduler.srtf),
        ("Priority NP", scheduler.priority_np),
        ("Priority P", scheduler.priority_p),
        ("Round Robin", lambda p: scheduler.round_robin(p, quantum) if quantum else None)
    ]

    results = {}
    for name, func in algorithms:
        if func:
            timeline = func(processes)
            pm, om = calculate_metrics(processes, timeline)
            results[name] = om
            print(f"\n{name}:")
            print_gantt_text(timeline)
            save_gantt(timeline, name, os.path.join(os.path.dirname(__file__), "..", "output"))
        else:
            results[name] = None

    print("\nComparison Table:")
    print("Algorithm\tAvg WT\tAvg TAT\tAvg RT\tCPU Util\tThroughput\tCtx Sw")
    for name, om in results.items():
        if om:
            print(f"{name}\t{om.avg_wt:.2f}\t{om.avg_tat:.2f}\t{om.avg_rt:.2f}\t{om.cpu_util:.2f}%\t{om.throughput:.2f}\t{om.context_switches}")
        else:
            print(f"{name}\tN/A")