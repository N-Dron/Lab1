import sys

# Хранилище данных (список словарей)
files = []

while True:
    print("\n--- МЕНЮ (Линейная версия) ---")
    print("1. Добавить файлы (начальное формирование)")
    print("2. Вывести каталог")
    print("3. Удалить файлы старее даты")
    print("4. Найти файл с макс. обращениями")
    print("5. Выход")

    choice = input("Выберите пункт: ")

    if choice == '1':
        try:
            n = int(input("Сколько файлов добавить? "))
            for i in range(n):
                print(f"Файл #{i + 1}")
                name = input("Имя файла: ")
                date = input("Дата создания (ГГГГ-ММ-ДД): ")
                # Простая проверка формата даты
                if len(date) != 10 or date[4] != '-' or date[7] != '-':
                    print("Ошибка формата даты! Используйте ГГГГ-ММ-ДД")
                    continue
                try:
                    access = int(input("Количество обращений: "))
                except ValueError:
                    print("Ошибка: введите число!")
                    continue

                # Добавление в список (структура данных)
                files.append({
                    'name': name,
                    'date': date,
                    'access': access
                })
        except ValueError:
            print("Ошибка ввода числа.")

    elif choice == '2':
        print("\n--- КАТАЛОГ ---")
        if not files:
            print("Каталог пуст.")
        else:
            print(f"{'Имя':<15} {'Дата':<12} {'Обращения':<10}")
            for f in files:
                print(f"{f['name']:<15} {f['date']:<12} {f['access']:<10}")

    elif choice == '3':
        limit_date = input("Введите дату, старее которой удалить (ГГГГ-ММ-ДД): ")
        # Фильтрация списка: оставляем только те, что >= даты
        initial_len = len(files)
        # Генератор списков создает новый список только с подходящими файлами
        files = [f for f in files if f['date'] >= limit_date]
        deleted_count = initial_len - len(files)
        print(f"Удалено файлов: {deleted_count}")

    elif choice == '4':
        if not files:
            print("Каталог пуст.")
        else:
            # Алгоритм поиска максимума прямо здесь
            max_file = files[0]
            for f in files:
                if f['access'] > max_file['access']:
                    max_file = f
            print(f"Самый популярный файл: {max_file['name']} ({max_file['access']} обр.)")

    elif choice == '5':
        print("Выход.")
        break
    else:
        print("Неверный пункт меню.")