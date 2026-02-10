# Структура данных передается как аргумент
def create_catalogue():
    new_files = []
    try:
        n = int(input("Сколько файлов добавить? "))
        for i in range(n):
            print(f"Файл #{i + 1}")
            name = input("Имя файла: ")
            date = input("Дата создания (ГГГГ-ММ-ДД): ")
            if len(date) != 10:  # Упрощенная проверка
                print("Неверный формат даты.")
                continue
            access = int(input("Количество обращений: "))
            new_files.append({'name': name, 'date': date, 'access': access})
    except ValueError:
        print("Ошибка ввода.")
    return new_files


def print_catalogue(file_list):
    print("\n--- КАТАЛОГ ---")
    if not file_list:
        print("Каталог пуст.")
        return
    print(f"{'Имя':<15} {'Дата':<12} {'Обращения':<10}")
    for f in file_list:
        print(f"{f['name']:<15} {f['date']:<12} {f['access']:<10}")


def delete_old_files(file_list):
    limit = input("Введите дату (ГГГГ-ММ-ДД), старее которой удалить: ")
    # Оставляем файлы, у которых дата больше или равна лимиту
    new_list = [f for f in file_list if f['date'] >= limit]
    print(f"Удалено {len(file_list) - len(new_list)} файлов.")
    return new_list


def find_top_file(file_list):
    if not file_list:
        print("Нет данных.")
        return
    # Использование встроенной функции max с ключом
    top = max(file_list, key=lambda x: x['access'])
    print(f"Топ файл: {top['name']} ({top['access']} обр.)")


def main():
    catalog = []
    while True:
        print("\n--- МЕНЮ (Модульная) ---")
        print("1. Создать/Добавить")
        print("2. Показать")
        print("3. Удалить старые")
        print("4. Топ файл")
        print("5. Выход")

        choice = input(">> ")

        if choice == '1':
            catalog.extend(create_catalogue())
        elif choice == '2':
            print_catalogue(catalog)
        elif choice == '3':
            catalog = delete_old_files(catalog)
        elif choice == '4':
            find_top_file(catalog)
        elif choice == '5':
            break


if __name__ == "__main__":
    main()