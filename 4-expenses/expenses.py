expenses: list[int] = []

def add_expense(expenses: list[int], value: int) -> None:
    """Добавляет расход в список."""
    expenses.append(value)

def delete_expence(expenses: list[int], index: int) -> None:
    """Удаляет расход по индексу."""
    del expenses[index]

def get_total(expenses: list[int]) -> int:
    """Возвращает сумму расходов."""
    return sum(expenses)

def get_average(expenses: list[int]) -> float:
    """Возвращает средний расход."""
    if not expenses:
        return 0
    return sum(expenses) / len(expenses)

def print_report(expenses: list[int]):
    """Печатает отчёт по расходам."""
    if not expenses:
        print("Расходов пока нет")
        return
    for i, value in enumerate(expenses, 1):
        print(f"{i}. {value} руб.")

while True:
    print("1. Добавить расход")
    print("2. Показать все расходы")
    print("3. Показать сумму")
    print("4. Средний расход")
    print("5. Удалить расход по номеру")
    print("6. Выход")

    choice = input("Выберите пункт: ").strip()

    if choice == "1":
        amount = int(input("Введите сумму: "))
        add_expense(expenses, amount)
        print(f"Добавлено: {amount} руб.\n")

    elif choice == "2":
        print_report(expenses)

    elif choice == "3":
        print(f"Итого: {get_total(expenses)} руб.\n")

    elif choice == "4":
        print(f"Среднее значение: {get_average(expenses):.2f} руб.\n")

    elif choice == "5":
        if not expenses:
            print("Расходов пока нет\n")
            continue
        print_report(expenses)
        index = int(input("Введите номер для удаления: "))
        if 1 <= index <= len(expenses):
            delete_expence(expenses, index - 1)
            print("Удалено\n")
        else:
            print("Неверный номер\n")

    elif choice == "6":
        print("Выход из программы")
        break

    else:
        print("Неверный пункт меню\n")