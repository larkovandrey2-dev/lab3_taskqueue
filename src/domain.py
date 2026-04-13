from src.descriptors import IntegerRangeValidator, StringValidator, TaskSummaryFormatter, StateValidator, TaskStatus
from datetime import datetime

class Task:
    __slots__ = ("_id", "_created_at", "_description", "_priority", "_state", "__dict__")
    priority = IntegerRangeValidator(min_value=1, max_value=5)
    description = StringValidator()
    state = StateValidator()
    summary = TaskSummaryFormatter()

    def __init__(self, task_id: int, description: str, priority: int) -> None:
        self._id = task_id
        self._created_at = datetime.now()
        self.description = description
        self.priority = priority
        self.state = TaskStatus.NEW

    def __add__(self, other) -> int:
        if isinstance(other, Task):
            return self.priority + other.priority
        if isinstance(other, int):
            return self.priority + other
        return NotImplemented

    def __radd__(self, other) -> int:
        if isinstance(other, int):
            return other + self.priority
        return NotImplemented
    @property
    def id(self) -> int:
        return self._id
    @property
    def created_at(self) -> datetime:
        return self._created_at
    @property
    def is_ready_for_execution(self) -> bool:
        return self.state == TaskStatus.NEW and bool(self.description)
