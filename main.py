"""Головний файл консольної програми Task Manager (менеджер завдань)."""

from tasks import Task, add_task, delete_task, mark_task_done, show_tasks


def print_menu() -> None:
    """Виводить головне меню програми."""
    print("\n=== Task Manager ===")
    print("1. Додати завдання")
    print("2. Переглянути список завдань")
    print("3. Позначити завдання як виконане")
    print("4. Видалити завдання")
    print("5. Вийти")


def prompt_task_number(
    tasks: list[Task],
    prompt_text: str,
    empty_message: str,
) -> int | None:
    """Показує список завдань і повертає введене ціле число або None у разі помилки."""
    if not tasks:
        print(empty_message)
        return None

    show_tasks(tasks)
    raw_number = input(prompt_text).strip()

    # Обробляємо некоректне введення
    try:
        task_number = int(raw_number)
    except ValueError:
        print("Помилка: потрібно ввести ціле число.")
        return None

    # Перевіряємо, чи існує завдання з таким номером
    if task_number < 1 or task_number > len(tasks):
        print(f"Помилка: введіть номер від 1 до {len(tasks)}.")
        return None

    return task_number


def main() -> None:
    """Запускає основний цикл взаємодії з користувачем."""
    tasks: list[Task] = []

    while True:
        print_menu()
        choice = input("Оберіть дію (1-5): ").strip()

        if choice == "1":
            title = input("Введіть текст завдання: ")
            if add_task(tasks, title):
                print("Завдання додано.")
            else:
                print("Помилка: назва завдання не може бути порожньою.")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            task_number = prompt_task_number(
                tasks,
                "Введіть номер виконаного завдання: ",
                "Список завдань порожній — нічого позначати.",
            )
            if task_number is None:
                continue

            completed_title = mark_task_done(tasks, task_number)
            if completed_title is not None:
                print(f"Завдання «{completed_title}» позначено як виконане.")
            else:
                print("Помилка: завдання з таким номером не існує.")

        elif choice == "4":
            task_number = prompt_task_number(
                tasks,
                "Введіть номер завдання для видалення: ",
                "Список завдань порожній — нічого видаляти.",
            )
            if task_number is None:
                continue

            removed_title = delete_task(tasks, task_number)
            if removed_title is not None:
                print(f"Завдання «{removed_title}» видалено.")
            else:
                print("Помилка: завдання з таким номером не існує.")

        elif choice == "5":
            print("До побачення!")
            break

        else:
            print("Невідома команда. Будь ласка, оберіть пункт від 1 до 5.")


if __name__ == "__main__":
    main()
