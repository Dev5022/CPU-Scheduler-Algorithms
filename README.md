# CPU Scheduler Simulator

A complete, runnable CPU Scheduling Simulator demonstrating core Operating Systems scheduling algorithms.

## Installation

1. Clone or download the project.
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the simulator: `python -m src.main`

### Menu Options

- Load processes from CSV
- Enter processes manually
- Choose algorithm or run all and compare

### CSV Input

Place `processes.csv` in the `data/` folder with format:

```
pid,arrival,burst,priority
P1,0,7,2
P2,1,5,1
```

### Algorithms

- FCFS: First Come First Serve
- SJF: Shortest Job First (non-preemptive)
- SRTF: Shortest Remaining Time First (preemptive)
- Priority NP: Priority Scheduling (non-preemptive)
- Priority P: Priority Scheduling (preemptive)
- RR: Round Robin

### Metrics

- CT: Completion Time
- TAT: Turnaround Time (CT - Arrival)
- WT: Waiting Time (TAT - Burst)
- RT: Response Time (First start - Arrival)
- CPU Utilization: Percentage of time CPU is busy
- Throughput: Processes per unit time
- Context Switches: Number of switches (for preemptive/RR)

### Example Output

[Include text examples of Gantt charts and tables]

### Complexity

- FCFS: O(n log n) for sorting
- SJF/SRTF: O(n^2) worst case
- Priority: O(n^2)
- RR: O(n * time)
