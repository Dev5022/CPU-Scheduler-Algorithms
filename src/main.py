import sys
import os
import datetime
sys.path.append(os.path.dirname(__file__))

from .parser import load_from_csv, input_manually, validate_processes, generate_random_processes, save_to_csv
from .scheduler import fcfs, sjf, srtf, priority_np, priority_p, round_robin
from .metrics import calculate_metrics, print_metrics
from .gantt import save_gantt
from .utils import print_gantt_text
from .compare import compare_all

def main():
    print("CPU Scheduler Simulator")
    print("1. Load from CSV")
    print("2. Enter manually")
    print("3. Generate random processes")
    choice = input("Choose: ")
    if choice == "1":
        filepath = os.path.join(os.path.dirname(__file__), "..", "data", "processes.csv")
        processes = load_from_csv(filepath)
    elif choice == "2":
        processes = input_manually()
    elif choice == "3":
        processes = generate_random_processes(10)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(os.path.dirname(__file__), "..", "data", f"random_processes_{timestamp}.csv")
        save_to_csv(processes, filepath)
        print(f"Random processes generated and saved to {filepath}")
    else:
        print("Invalid choice")
        return
    validate_processes(processes)

    print("Algorithms:")
    print("1. FCFS")
    print("2. SJF")
    print("3. SRTF")
    print("4. Priority NP")
    print("5. Priority P")
    print("6. Round Robin")
    print("7. Compare All")
    algo_choice = input("Choose algorithm: ")

    if algo_choice == "7":
        quantum = None
        if input("Include RR? (y/n): ").lower() == "y":
            quantum = int(input("Quantum: "))
        compare_all(processes, quantum)
    else:
        algos = {
            "1": ("FCFS", fcfs),
            "2": ("SJF", sjf),
            "3": ("SRTF", srtf),
            "4": ("Priority NP", priority_np),
            "5": ("Priority P", priority_p),
            "6": ("Round Robin", lambda p: round_robin(p, int(input("Quantum: "))))
        }
        name, func = algos[algo_choice]
        timeline = func(processes)
        pm, om = calculate_metrics(processes, timeline)
        print(f"\n{name}:")
        print_gantt_text(timeline)
        print_metrics(pm, om)
        save_gantt(timeline, name, os.path.join(os.path.dirname(__file__), "..", "output"))

if __name__ == "__main__":
    main()