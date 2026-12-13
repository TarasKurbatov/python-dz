"""Работа с заказами: создание, список, редактирование, удаление."""


def create_order(order_id: int, title: str, amount: float, email: str,
                 status: str, tags: set[str], created_at: str,
                 due: str | None = None) -> dict:
    """Создаёт новый заказ и возвращает его словарь."""
    pass


def list_orders(orders: list[dict]) -> list[dict]:
    """Возвращает список заказов (возможно, с фильтрацией)."""
    pass


def edit_order(order: dict, **fields) -> dict:
    """Редактирует поля заказа и возвращает обновлённый заказ."""
    pass


def remove_order(orders: list[dict], order_id: int) -> list[dict]:
    """Удаляет заказ по id и возвращает обновлённый список."""
    pass