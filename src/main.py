from src.domain import Task
from src.enums import TaskStatus
from src.queue import TaskQueue

if __name__ == '__main__':
    print("ИНИЦИАЛИЗАЦИЯ ОЧЕРЕДИ ЗАДАЧ")
    queue = TaskQueue()
    task1 = Task(task_id=1, description="Настроить БД", priority=5)
    task2 = Task(task_id=2, description="Написать API", priority=2)
    task3 = Task(task_id=3, description="Сделать дизайн", priority=4)
    task4 = Task(task_id=4, description="Протестировать код", priority=3)

    task2.state = TaskStatus.IN_PROGRESS

    queue.add_task(task1)
    queue.add_task(task2)
    queue.add_task(task3)
    queue.add_task(task4)

    print(f"Количество задач в очереди (проверка __len__): {len(queue)}\n")

    print("1. ПРОТОКОЛ ИТЕРАЦИИ (ЦИКЛ FOR)")
    for task in queue:
        print(f"- {task.summary}")

    print("\n2. ПОВТОРНЫЙ ОБХОД")
    ids = [task.id for task in queue]
    print(f"ID всех задач при повторном обходе: {ids}")

    print("\n3. ЛЕНИВЫЕ ФИЛЬТРЫ (ГЕНЕРАТОРЫ)")
    print("Задачи в статусе IN_PROGRESS:")
    for task in queue.filter_by_status(TaskStatus.IN_PROGRESS):
        print(f"- {task.summary}")

    print("\nЗадачи с приоритетом >= 4:")
    priority_gen = queue.filter_by_priority(4)
    print(f"Тип возвращаемого объекта: {type(priority_gen)}")
    for task in priority_gen:
        print(f"- {task.summary}")

    print("\n4. СОВМЕСТИМОСТЬ СО СТАНДАРТНЫМИ ФУНКЦИЯМИ")
    done_tasks_list = list(queue.filter_by_status(TaskStatus.DONE))
    print(f"Количество завершенных задач (через list): {len(done_tasks_list)}")
    total_priority = sum(task.priority for task in queue)
    print(f"Сумма приоритетов всех задач: {total_priority}")
