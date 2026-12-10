books: dict[str, str] = {}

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

while True:
    print("1. Добавить книгу")
    print("2. Вывести список всех книг")
    print("3. Вывести список всех уникальных авторов")
    print("4. Выход из программы")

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
        print("Выход из программы")
        break

    else:
        print("Неверный пункт меню\n")
