from collections.abc import Iterator
from src.domain import Task
from src.enums import TaskStatus

class TaskQueueIterator:
    def __init__(self, tasks) -> None:
        self.tasks = tasks
        self.index = 0
    def __iter__(self) -> 'TaskQueueIterator':
        return self
    def __next__(self) -> Task:
        if self.index < len(self.tasks):
            current = self.tasks[self.index]
            self.index += 1
            return current
        else:
            raise StopIteration






class TaskQueue:
    def __init__(self) -> None:
        self._tasks: list[Task] = []
    def add_task(self, task: Task) -> None:
        self._tasks.append(task)

    def __iter__(self) -> TaskQueueIterator:
        return TaskQueueIterator(self._tasks)
    def __len__(self) -> int:
        return len(self._tasks)


    def filter_by_status(self, status: TaskStatus) -> Iterator[Task]:
        for task in self:
            if task.state == status:
                yield task

    def filter_by_priority(self, min_priority: int) -> Iterator[Task]:
        for task in self:
            if task.priority >= min_priority:
                yield task

    def get_ready_tasks(self) -> Iterator[Task]:
        for task in self:
            if task.is_ready_for_execution:
                yield task
