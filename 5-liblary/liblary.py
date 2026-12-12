import sys


class LibraryError(Exception):
    """Базовая ошибка библиотеки."""
    pass


class InvalidAction(LibraryError):
    """Неизвестная команда."""
    pass


class InvalidParams(LibraryError):
    """Некорректные параметры команды."""
    pass


class InvalidSortParam(InvalidParams):
    """Неверный параметр сортировки (не name/author)."""
    pass


books: dict[str, str] = {
    "Война и мир": "Толстой",
    "Анна Каренина": "Толстой",
    "Смерть Ивана Ильича": "Толстой",
    "Преступление и наказание": "Достоевский",
    "Идиот": "Достоевский",
}


def add_book(name: str, author: str) -> None:
    """Добавляет книгу в библиотеку."""
    books[name] = author


def show_books(books: dict[str, str]) -> None:
    """Показать список всех книг."""
    print("Список книг:")
    for name, author in books.items():
        print(f"Название: {name}, автор: {author}")


def show_authors(books: dict[str, str]) -> None:
    """Показать список всех уникальных авторов."""
    unique_authors: set[str] = set(books.values())
    print("Список всех уникальных авторов:")
    for author in unique_authors:
        print(f"Имя: {author}")


def do_sort(by: str) -> None:
    """Сортирует книги по name или author, подготавливая строки через map."""
    if by not in ("name", "author"):
        raise InvalidSortParam(
            f"Неверный параметр сортировки: {by!r}. Ожидается: name или author"
        )

    key_index = 0 if by == "name" else 1
    lines = map(lambda item: f"{item[0]} — {item[1]}", books.items())
    for line in sorted(lines, key=lambda s: s.split(" — ")[key_index].lower()):
        print(line)


def do_filter(query: str) -> None:
    """Фильтрует книги по подстроке (название или автор) через filter."""
    matched = filter(
        lambda item: query.lower() in item[0].lower()
        or query.lower() in item[1].lower(),
        books.items(),
    )
    lines = map(lambda item: f"{item[0]} — {item[1]}", matched)
    for line in lines:
        print(line)


def run_cli() -> None:
    """Режим командной строки: python script.py <action> [параметр]."""
    action = sys.argv[1]

    try:
        if action == "filter":
            if len(sys.argv) < 3:
                raise InvalidParams("Не передан текст фильтра: filter <строка>")
            do_filter(sys.argv[2])
        elif action == "sort":
            if len(sys.argv) < 3:
                raise InvalidParams("Не передан параметр сортировки: sort name|author")
            do_sort(sys.argv[2])
        else:
            raise InvalidAction(f"Неизвестная команда: {action}")
    except LibraryError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


def run_menu() -> None:
    """Интерактивное меню."""
    while True:
        print("1. Добавить книгу")
        print("2. Вывести список всех книг")
        print("3. Вывести список всех уникальных авторов")
        print("4. Отсортировать или отфильтровать библиотеку")
        print("5. Выход из программы")

        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            name = input("Название книги: ").strip()
            author = input("Автор книги: ").strip()
            add_book(name, author)
            print(f"Добавлена книга. Название: {name}, автор: {author}\n")

        elif choice == "2":
            show_books(books)

        elif choice == "3":
            show_authors(books)

        elif choice == "4":
            raw = input("Введите filter <строка> или sort name|author: ").strip()
            args = raw.split()

            try:
                if not args:
                    raise InvalidParams("Аргументы не введены")

                action = args[0]
                params = args[1:]

                if action == "filter":
                    if not params:
                        raise InvalidParams("Не передан текст фильтра для filter")
                    do_filter(" ".join(params))
                elif action == "sort":
                    if not params:
                        raise InvalidParams("Не передан параметр сортировки для sort")
                    do_sort(params[0])
                else:
                    raise InvalidAction(f"Неизвестная команда: {action}")
            except LibraryError as e:
                print(f"Ошибка: {e}\n")

        elif choice == "5":
            print("Выход из программы")
            break

        else:
            print("Неверный пункт меню\n")


if len(sys.argv) > 1:
    run_cli()
else:
    run_menu()