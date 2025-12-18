from ..models import ScheduleEvent

def priority_np(processes):
    processes = sorted(processes, key=lambda p: (p.arrival, p.pid))
    timeline = []
    current_time = 0
    remaining = processes[:]
    while remaining:
        arrived = [p for p in remaining if p.arrival <= current_time]
        if not arrived:
            next_arrival = min(p.arrival for p in remaining)
            timeline.append(ScheduleEvent(current_time, next_arrival, "IDLE"))
            current_time = next_arrival
            continue
        arrived.sort(key=lambda p: (p.priority, p.arrival, p.pid))
        p = arrived[0]
        timeline.append(ScheduleEvent(current_time, current_time + p.burst, p.pid))
        current_time += p.burst
        remaining.remove(p)
    return timeline