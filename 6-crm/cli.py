"""CLI-интерфейс CRM."""
from orders import create_order, list_orders, edit_order, remove_order


def add_order() -> None:
    """Ввод данных и создание заказа."""
    title = input("Название заказа: ").strip()

    try:
        amount = float(input("Сумма: ").replace(",", "."))
    except ValueError:
        print("Ошибка: сумма должна быть числом")
        return

    email = input("Email: ").strip()

    raw_tags = input("Теги через пробел (Enter — без тегов): ").strip()
    tags = set(raw_tags.split()) if raw_tags else set()

    due_raw = input("Дедлайн ISO (Enter — без дедлайна): ").strip()
    due = due_raw or None

    order = create_order(title, amount, email, tags=tags, due=due)
    print(f"Создан заказ #{order['id']}: {order['title']} на сумму {order['amount']} руб")


def show_orders() -> None:
    """Показать все заказы."""
    orders = list_orders()
    if not orders:
        print("Заказов нет")
        return
    for order in orders:
        print(f"#{order['id']} {order['title']} — {order['amount']} руб. "
              f"[{order['status']}] {order['email']}")
        if order["tags"]:
            print(f"   теги: {', '.join(order['tags'])}")
        if order["due"]:
            print(f"   дедлайн: {order['due']}")


def change_order() -> None:
    """Редактировать заказ по id."""
    try:
        order_id = int(input("ID заказа: "))
    except ValueError:
        print("Ошибка: ID должен быть целым числом")
        return

    print("Что изменить? (title / amount / email / status)")
    field = input("Поле: ").strip()

    if field == "title":
        value = input("Новое название: ").strip()
    elif field == "amount":
        try:
            value = float(input("Новая сумма: ").replace(",", "."))
        except ValueError:
            print("Ошибка: сумма должна быть числом")
            return
    elif field == "email":
        value = input("Новый email: ").strip()
    elif field == "status":
        value = input("Новый статус (new/in_progress/done/cancelled): ").strip()
    else:
        print("Неизвестное поле")
        return

    order = edit_order(order_id, **{field: value})
    if order is None:
        print(f"Заказ #{order_id} не найден")
    else:
        print(f"Заказ #{order_id} обновлён: {order['title']}")


def delete_order() -> None:
    """Удалить заказ по id."""
    try:
        order_id = int(input("ID заказа: "))
    except ValueError:
        print("Ошибка: ID должен быть целым числом")
        return

    if remove_order(order_id):
        print(f"Заказ #{order_id} удалён")
    else:
        print(f"Заказ #{order_id} не найден")


def main() -> None:
    """Точка входа CLI."""
    while True:
        print("1. Добавить заказ")
        print("2. Показать все заказы")
        print("3. Редактировать заказ")
        print("4. Удалить заказ")
        print("5. Выход")

        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            add_order()
        elif choice == "2":
            show_orders()
        elif choice == "3":
            change_order()
        elif choice == "4":
            delete_order()
        elif choice == "5":
            break
        else:
            print("Неверный пункт меню")