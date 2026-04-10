import unittest
import types
from src.domain import Task
from src.enums import TaskStatus
from src.queue import TaskQueue, TaskQueueIterator


class TestTaskQueue(unittest.TestCase):
    def setUp(self) -> None:
        self.queue = TaskQueue()
        self.task1 = Task(task_id=1, description="Задача 1", priority=5)
        self.task2 = Task(task_id=2, description="Задача 2", priority=2)
        self.task3 = Task(task_id=3, description="Задача 3", priority=4)
        self.task2.state = TaskStatus.IN_PROGRESS
        self.task3.state = TaskStatus.IN_PROGRESS
        self.task3.state = TaskStatus.DONE
        self.queue.add_task(self.task1)
        self.queue.add_task(self.task2)
        self.queue.add_task(self.task3)

    def test_add_task_and_len(self):
        self.assertEqual(len(self.queue), 3)
        new_task = Task(task_id=4, description="Задача 4", priority=1)
        self.queue.add_task(new_task)
        self.assertEqual(len(self.queue), 4)

    def test_iterator_protocol_and_stop_iteration(self):
        iterator = iter(self.queue)
        self.assertIsInstance(iterator, TaskQueueIterator)
        self.assertEqual(next(iterator), self.task1)
        self.assertEqual(next(iterator), self.task2)
        self.assertEqual(next(iterator), self.task3)
        with self.assertRaises(StopIteration):
            next(iterator)

    def test_repeated_iteration(self):
        tasks_first_pass = [task.id for task in self.queue]
        self.assertEqual(tasks_first_pass, [1, 2, 3])
        tasks_second_pass = [task.id for task in self.queue]
        self.assertEqual(tasks_second_pass, [1, 2, 3])

    def test_filter_by_status(self):
        generator = self.queue.filter_by_status(TaskStatus.IN_PROGRESS)
        self.assertIsInstance(generator, types.GeneratorType)
        filtered_tasks = list(generator)
        self.assertEqual(len(filtered_tasks), 1)
        self.assertEqual(filtered_tasks[0], self.task2)

    def test_filter_by_priority(self):
        filtered_tasks = list(self.queue.filter_by_priority(4))
        self.assertEqual(len(filtered_tasks), 2)
        self.assertIn(self.task1, filtered_tasks)
        self.assertIn(self.task3, filtered_tasks)

    def test_get_ready_tasks(self):
        ready_tasks = list(self.queue.get_ready_tasks())
        self.assertEqual(len(ready_tasks), 1)
        self.assertEqual(ready_tasks[0], self.task1)

    def test_standard_python_functions(self):
        queue_as_list = list(self.queue)
        self.assertEqual(queue_as_list, [self.task1, self.task2, self.task3])
        total_priority = sum(task.priority for task in self.queue)
        self.assertEqual(total_priority, 11)


if __name__ == '__main__':
    unittest.main()
