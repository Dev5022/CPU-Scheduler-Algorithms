from dataclasses import dataclass

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int

@dataclass
class ScheduleEvent:
    start: int
    end: int
    pid: str

@dataclass
class ProcessMetrics:
    pid: str
    ct: int
    tat: int
    wt: int
    rt: int

@dataclass
class OverallMetrics:
    avg_wt: float
    avg_tat: float
    avg_rt: float
    cpu_util: float
    throughput: float
    context_switches: int