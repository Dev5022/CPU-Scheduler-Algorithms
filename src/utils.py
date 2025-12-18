def sort_processes(processes, key_func, reverse=False):
    return sorted(processes, key=lambda p: (key_func(p), p.arrival, p.pid))

def find_min_time(processes):
    return min(p.arrival for p in processes) if processes else 0

def find_max_time(timeline):
    return max(e.end for e in timeline) if timeline else 0

def count_context_switches(timeline):
    switches = 0
    prev_pid = None
    for event in timeline:
        if event.pid != prev_pid and prev_pid is not None:
            switches += 1
        prev_pid = event.pid
    return switches

def print_gantt_text(timeline):
    print("Gantt Chart:")
    for event in timeline:
        print(f"{event.start}-{event.end}: {event.pid}", end=" ")
    print()