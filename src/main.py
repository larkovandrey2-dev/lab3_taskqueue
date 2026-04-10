from src.domain import Task
from src.enums import TaskStatus
from src.queue import TaskQueue

if __name__ == '__main__':
    queue = TaskQueue()

    task1 = Task(task_id=1, description="Настроить БД", priority=5)
    task2 = Task(task_id=2, description="Написать API", priority=4)
    task3 = Task(task_id=3, description="Сделать дизайн", priority=2)
    task4 = Task(task_id=4, description="Протестировать код", priority=3)
    task1.state = TaskStatus.IN_PROGRESS
    queue.add_task(task1)
    queue.add_task(task2)
    queue.add_task(task3)
    queue.add_task(task4)

    print("1. Проверка протокола итерации")
    for task in queue:
        print(task.summary)

    print("\n2. Проверка повторного обхода")
    for task in queue:
        print(f"Повторный обход: {task.id}")

    print("\n3. Ленивые фильтры")

    print("Фильтр: Статус NEW")
    new_tasks_gen = queue.filter_by_status(TaskStatus.NEW)
    print(f"Тип объекта фильтра: {type(new_tasks_gen)}")
    for task in new_tasks_gen:
        print(task.summary)

    print("\nФильтр: Приоритет >= 4")
    for task in queue.filter_by_priority(4):
        print(task.summary)

    print("\nФильтр: Готовы к выполнению (Статус NEW и есть описание)")
    for task in queue.get_ready_tasks():
        print(task.summary)

    print("\n4. Совместимость со стандартными функциями (list, sum, len) ===")
    list_of_tasks = list(queue.filter_by_status(TaskStatus.NEW))
    print(f"Количество новых задач (через list): {len(list_of_tasks)}")
    total_priority = sum(task.priority for task in queue)
    print(f"Сумма приоритетов всех задач в очереди: {total_priority}")

    print(f"Всего задач в коллекции (через len): {len(queue)}")
