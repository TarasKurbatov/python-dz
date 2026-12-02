expenses = {}

while True:
    print("1. Добавить расход")
    print("2. Показать все расходы")
    print("3. Показать сумму и средний расход")
    print("4. Удалить расход по номеру")
    print("5. Выход")

    choice = input("Выберите пункт: ").strip()

    if choice == "5":
        print("Выход из программы")
        break
    else:
        print("Этот пункт пока не реализован\n")