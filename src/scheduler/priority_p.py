from ..models import ScheduleEvent

def priority_p(processes):
    processes = sorted(processes, key=lambda p: (p.arrival, p.pid))
    timeline = []
    current_time = 0
    remaining = {p.pid: p.burst for p in processes}
    remaining_list = processes[:]
    last_pid = None
    while remaining_list:
        arrived = [p for p in remaining_list if p.arrival <= current_time]
        if not arrived:
            next_arrival = min(p.arrival for p in remaining_list)
            if last_pid:
                timeline[-1].end = next_arrival
            else:
                timeline.append(ScheduleEvent(current_time, next_arrival, "IDLE"))
            current_time = next_arrival
            continue
        arrived.sort(key=lambda p: (p.priority, p.arrival, p.pid))
        p = arrived[0]
        if last_pid == p.pid:
            timeline[-1].end += 1
        else:
            if last_pid:
                timeline[-1].end = current_time
            timeline.append(ScheduleEvent(current_time, current_time + 1, p.pid))
        remaining[p.pid] -= 1
        if remaining[p.pid] == 0:
            remaining_list.remove(p)
        last_pid = p.pid
        current_time += 1
    return timeline