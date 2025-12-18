import unittest
from src.models import Process, ScheduleEvent, ProcessMetrics, OverallMetrics
from src.metrics import calculate_metrics

class TestMetrics(unittest.TestCase):
    def test_calculate_metrics(self):
        processes = [
            Process("P1", 0, 5, 1),
            Process("P2", 1, 3, 2)
        ]
        timeline = [
            ScheduleEvent(0, 5, "P1"),
            ScheduleEvent(5, 8, "P2")
        ]
        pm, om = calculate_metrics(processes, timeline)
        self.assertEqual(len(pm), 2)
        self.assertEqual(pm[0].ct, 5)
        self.assertEqual(pm[0].tat, 5)
        self.assertEqual(pm[0].wt, 0)
        self.assertEqual(pm[0].rt, 0)
        self.assertEqual(pm[1].ct, 8)
        self.assertEqual(pm[1].tat, 7)
        self.assertEqual(pm[1].wt, 4)
        self.assertEqual(pm[1].rt, 4)
        self.assertAlmostEqual(om.avg_wt, 2.0)
        self.assertAlmostEqual(om.avg_tat, 6.0)
        self.assertAlmostEqual(om.avg_rt, 2.0)
        self.assertEqual(om.cpu_util, 100.0)
        self.assertEqual(om.context_switches, 1)

if __name__ == "__main__":
    unittest.main()