import csv
import random
from .models import Process

def load_from_csv(filepath: str) -> list[Process]:
    processes = []
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            processes.append(Process(
                pid=row['pid'],
                arrival=int(row['arrival']),
                burst=int(row['burst']),
                priority=int(row['priority'])
            ))
    return processes

def input_manually() -> list[Process]:
    n = int(input("Enter number of processes: "))
    processes = []
    for i in range(n):
        pid = input(f"Process {i+1} PID: ")
        arrival = int(input(f"Arrival time: "))
        burst = int(input(f"Burst time: "))
        priority = int(input(f"Priority: "))
        processes.append(Process(pid, arrival, burst, priority))
    return processes

def validate_processes(processes: list[Process]):
    for p in processes:
        if p.arrival < 0 or p.burst <= 0 or not isinstance(p.priority, int):
            raise ValueError(f"Invalid process: {p}")

def generate_random_processes(num=10) -> list[Process]:
    processes = []
    for i in range(1, num + 1):
        pid = f"P{i}"
        arrival = random.randint(0, 10)
        burst = random.randint(1, 10)
        priority = random.randint(1, 5)
        processes.append(Process(pid, arrival, burst, priority))
    return processes

def save_to_csv(processes: list[Process], filepath: str):
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['pid', 'arrival', 'burst', 'priority'])
        for p in processes:
            writer.writerow([p.pid, p.arrival, p.burst, p.priority])