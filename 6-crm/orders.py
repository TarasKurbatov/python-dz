"""Работа с заказами: создание, список, редактирование, удаление."""


from datetime import datetime, timezone

orders: list[dict] = []

def create_order(title: str, amount: float, email: str,
                 tags: set[str] | None = None,
                 due: str | None = None,
                 status: str = "new") -> dict:
    """Создаёт заказ, добавляет в глобальный orders и возвращает его."""
    order_id = max((o["id"] for o in orders), default=0) + 1
    order = {
        "id": order_id,
        "title": title,
        "amount": amount,
        "email": email,
        "status": status,
        "tags": tags or set(),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "due": due,
        "closed_at": None,
    }
    orders.append(order)
    return order

def list_orders() -> list[dict]:
    """Возвращает список всех заказов."""
    return orders

def edit_order(order_id: int, **fields) -> dict | None:
    """Редактирует поля заказа по id."""
    for order in orders:
        if order["id"] == order_id:
            order.update(fields)
            return order
    return None


def remove_order(order_id: int) -> bool:
    """Удаляет заказ по id. Возвращает True, если удалён, иначе False."""
    for i, order in enumerate(orders):
        if order["id"] == order_id:
            del orders[i]
            return True
    return False