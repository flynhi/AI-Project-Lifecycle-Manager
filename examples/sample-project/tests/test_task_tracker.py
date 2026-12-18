import unittest

from task_tracker import TaskTracker


class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.tracker = TaskTracker()

    def test_add_trims_title(self):
        task = self.tracker.add("  Write documentation  ")
        self.assertEqual(task.title, "Write documentation")

    def test_add_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            self.tracker.add("   ")

    def test_list_returns_added_tasks(self):
        self.tracker.add("First")
        self.tracker.add("Second")
        self.assertEqual([task.title for task in self.tracker.list_tasks()], ["First", "Second"])


if __name__ == "__main__":
    unittest.main()
