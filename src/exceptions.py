import traceback

class TaskDomainError(Exception):
    def __init__(self, message: str):
        tb = "".join(traceback.format_stack()[:-1])
        full_message = f"{message}\n\n[Локальный Traceback]:\n{tb}"
        super().__init__(full_message)
class ValidationError(TaskDomainError):
    """Ошибка валидации"""
class StateError(TaskDomainError):
    """Ошибка перехода статуса"""
