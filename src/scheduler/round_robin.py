from ..models import ScheduleEvent
from collections import deque

def round_robin(processes, quantum):
    processes = sorted(processes, key=lambda p: (p.arrival, p.pid))
    timeline = []
    current_time = 0
    remaining = {p.pid: p.burst for p in processes}
    queue = deque()
    remaining_list = processes[:]
    last_pid = None
    while remaining_list or queue:
        # Add arrived to queue
        while remaining_list and remaining_list[0].arrival <= current_time:
            queue.append(remaining_list.pop(0))
        if not queue:
            if remaining_list:
                next_arrival = min(p.arrival for p in remaining_list)
                if last_pid:
                    timeline[-1].end = next_arrival
                else:
                    timeline.append(ScheduleEvent(current_time, next_arrival, "IDLE"))
                current_time = next_arrival
                continue
            else:
                break
        p = queue.popleft()
        run_time = min(quantum, remaining[p.pid])
        if last_pid == p.pid:
            timeline[-1].end += run_time
        else:
            if last_pid:
                timeline[-1].end = current_time
            timeline.append(ScheduleEvent(current_time, current_time + run_time, p.pid))
        remaining[p.pid] -= run_time
        current_time += run_time
        if remaining[p.pid] > 0:
            queue.append(p)
        else:
            remaining_list = [r for r in remaining_list if r.pid != p.pid]
        last_pid = p.pid
    return timeline