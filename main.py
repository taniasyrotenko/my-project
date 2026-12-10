
"""Головний файл консольної програми Task Manager (менеджер завдань)."""

from tasks import add_task, delete_task, show_tasks, search_tasks, count_tasks


def print_menu() -> None:
    """Виводить головне меню програми."""
    print("\n=== Task Manager ===")
    print("1. Додати завдання")
    print("2. Переглянути список завдань")
    print("3. Видалити завдання")
    print("4. Знайти завдання")
    print("5. Порахувати кількість завдань")
    print("6. Вийти")


def main() -> None:
    """Запускає основний цикл взаємодії з користувачем."""
    tasks: list[str] = []

    while True:
        print_menu()
        choice = input("Оберіть дію (1-6): ").strip()

        if choice == "1":
            title = input("Введіть текст завдання: ")
            if add_task(tasks, title):
                print("Завдання додано.")
            else:
                print("Помилка: назва завдання не може бути порожньою.")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            if not tasks:
                print("Список завдань порожній — нічого видаляти.")
                continue

            show_tasks(tasks)
            raw_number = input("Введіть номер завдання для видалення: ").strip()

            # Обробляємо некоректне введення
            try:
                task_number = int(raw_number)
            except ValueError:
                print("Помилка: потрібно ввести ціле число.")
                continue

            removed = delete_task(tasks, task_number)
            if removed is not None:
                print(f"Завдання «{removed}» видалено.")
            else:
                print("Помилка: завдання з таким номером не існує.")

        elif choice == "4":
            query = input("Введіть слово або частину назви для пошуку: ")
            results = search_tasks(tasks, query)

            if results:
                print("\nЗнайдені завдання:")
                for index, task in enumerate(results, start=1):
                    print(f"{index}. {task}")
            else:
                print("Завдань за таким запитом не знайдено.")

        elif choice == "5":
            total = count_tasks(tasks)
            print(f"Усього завдань: {total}")

        elif choice == "6":
            print("До побачення!")
            break

        else:
            print("Невідома команда. Будь ласка, оберіть пункт від 1 до 6.")


if __name__ == "__main__":
    main()
