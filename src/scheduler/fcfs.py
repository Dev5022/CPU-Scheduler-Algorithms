from ..models import ScheduleEvent

def fcfs(processes):
    sorted_p = sorted(processes, key=lambda p: (p.arrival, p.pid))
    timeline = []
    current_time = 0
    for p in sorted_p:
        if current_time < p.arrival:
            timeline.append(ScheduleEvent(current_time, p.arrival, "IDLE"))
            current_time = p.arrival
        timeline.append(ScheduleEvent(current_time, current_time + p.burst, p.pid))
        current_time += p.burst
    return timeline