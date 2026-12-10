"""Модуль із функціями для роботи зі списком завдань."""

from typing import TypedDict


class Task(TypedDict):
    """Описує одне завдання та його статус виконання."""

    title: str
    done: bool


def _get_valid_index(tasks: list[Task], task_number: int) -> int | None:
    """Повертає 0-based індекс завдання або None, якщо номер поза межами списку."""
    if task_number < 1 or task_number > len(tasks):
        return None
    return task_number - 1


def add_task(tasks: list[Task], title: str) -> bool:
    """Додає нове невиконане завдання до списку, якщо його текст не порожній."""
    cleaned_title = title.strip()
    if not cleaned_title:
        return False

    tasks.append({"title": cleaned_title, "done": False})
    return True


def show_tasks(tasks: list[Task]) -> None:
    """Виводить список завдань із нумерацією та статусом виконання."""
    if not tasks:
        print("Список завдань порожній.")
        return

    print("\nВаші завдання:")
    for index, task in enumerate(tasks, start=1):
        status = "виконане" if task["done"] else "невиконане"
        print(f"{index}. [{status}] {task['title']}")


def mark_task_done(tasks: list[Task], task_number: int) -> str | None:
    """Позначає завдання за номером (від 1) як виконане та повертає його назву або None."""
    index = _get_valid_index(tasks, task_number)
    if index is None:
        return None

    tasks[index]["done"] = True
    return tasks[index]["title"]


def delete_task(tasks: list[Task], task_number: int) -> str | None:
    """Видаляє завдання за номером (від 1) і повертає його текст або None."""
    index = _get_valid_index(tasks, task_number)
    if index is None:
        return None

    removed_task = tasks.pop(index)
    return removed_task["title"]
