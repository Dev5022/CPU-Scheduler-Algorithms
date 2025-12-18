from .models import ProcessMetrics, OverallMetrics, ScheduleEvent
from .utils import count_context_switches, find_max_time

def calculate_metrics(processes, timeline):
    # Calculate completion times
    ct = {}
    rt = {}
    for event in timeline:
        if event.pid != "IDLE":
            if event.pid not in ct:
                rt[event.pid] = event.start
            ct[event.pid] = event.end

    # For processes not completed, assume not run, but all should be completed
    process_metrics = []
    total_wt = 0
    total_tat = 0
    total_rt = 0
    for p in processes:
        if p.pid in ct:
            tat = ct[p.pid] - p.arrival
            wt = tat - p.burst
            response = rt[p.pid] - p.arrival
            process_metrics.append(ProcessMetrics(p.pid, ct[p.pid], tat, wt, response))
            total_wt += wt
            total_tat += tat
            total_rt += response
        else:
            # Not completed, but assume all are
            pass

    n = len(process_metrics)
    avg_wt = total_wt / n if n else 0
    avg_tat = total_tat / n if n else 0
    avg_rt = total_rt / n if n else 0

    max_time = find_max_time(timeline)
    busy_time = sum(e.end - e.start for e in timeline if e.pid != "IDLE")
    cpu_util = (busy_time / max_time) * 100 if max_time else 0
    throughput = n / max_time if max_time else 0
    context_switches = count_context_switches(timeline)

    overall = OverallMetrics(avg_wt, avg_tat, avg_rt, cpu_util, throughput, context_switches)

    return process_metrics, overall

def print_metrics(process_metrics, overall):
    print("Process Metrics:")
    print("PID\tCT\tTAT\tWT\tRT")
    for pm in process_metrics:
        print(f"{pm.pid}\t{pm.ct}\t{pm.tat}\t{pm.wt}\t{pm.rt}")
    print(f"\nOverall Metrics:")
    print(f"Avg WT: {overall.avg_wt:.2f}")
    print(f"Avg TAT: {overall.avg_tat:.2f}")
    print(f"Avg RT: {overall.avg_rt:.2f}")
    print(f"CPU Utilization: {overall.cpu_util:.2f}%")
    print(f"Throughput: {overall.throughput:.2f}")
    print(f"Context Switches: {overall.context_switches}")