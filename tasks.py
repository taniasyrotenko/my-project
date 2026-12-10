
"""Модуль із функціями для роботи зі списком завдань."""


def add_task(tasks: list[str], title: str) -> bool:
    """Додає нове завдання до списку, якщо його текст не порожній."""
    cleaned_title = title.strip()
    if not cleaned_title:
        return False

    tasks.append(cleaned_title)
    return True


def show_tasks(tasks: list[str]) -> None:
    """Виводить список завдань із нумерацією, починаючи з 1."""
    if not tasks:
        print("Список завдань порожній.")
        return

    print("\nВаші завдання:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def delete_task(tasks: list[str], task_number: int) -> str | None:
    """Видаляє завдання за номером (від 1) і повертає його текст або None."""
    # Перевіряємо, що номер входить у межі наявного списку завдань
    if task_number < 1 or task_number > len(tasks):
        return None

    return tasks.pop(task_number - 1)


def search_tasks(tasks: list[str], query: str) -> list[str]:
    """Шукає завдання за текстом і повертає список збігів."""
    cleaned_query = query.strip().lower()

    if not cleaned_query:
        return []

    return [
        task for task in tasks
        if cleaned_query in task.lower()
    ]


def count_tasks(tasks: list[str]) -> int:
    """Повертає кількість завдань у списку."""
    return len(tasks)
