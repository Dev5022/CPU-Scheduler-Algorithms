import unittest
from src.models import Process
from src.scheduler import fcfs, sjf

class TestSchedulers(unittest.TestCase):
    def test_fcfs(self):
        processes = [
            Process("P1", 0, 5, 1),
            Process("P2", 1, 3, 2)
        ]
        timeline = fcfs(processes)
        self.assertEqual(len(timeline), 2)
        self.assertEqual(timeline[0].pid, "P1")
        self.assertEqual(timeline[0].start, 0)
        self.assertEqual(timeline[0].end, 5)
        self.assertEqual(timeline[1].pid, "P2")
        self.assertEqual(timeline[1].start, 5)
        self.assertEqual(timeline[1].end, 8)

    def test_sjf(self):
        processes = [
            Process("P1", 0, 5, 1),
            Process("P2", 1, 3, 2)
        ]
        timeline = sjf(processes)
        self.assertEqual(len(timeline), 2)
        self.assertEqual(timeline[0].pid, "P1")
        self.assertEqual(timeline[0].start, 0)
        self.assertEqual(timeline[0].end, 5)
        self.assertEqual(timeline[1].pid, "P2")
        self.assertEqual(timeline[1].start, 5)
        self.assertEqual(timeline[1].end, 8)

if __name__ == "__main__":
    unittest.main()