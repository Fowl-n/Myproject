import os
import time

FILENAME = "library.txt"

MIN_YEAR = 1500
MAX_YEAR = time.localtime().tm_year


def load_books():
    books = []
    if not os.path.exists(FILENAME):
        return books
    with open(FILENAME, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) != 6:
                continue
            book = {
                "id": int(parts[0]),
                "title": parts[1],
                "author": parts[2],
                "year": int(parts[3]),
                "total": int(parts[4]),
                "issued": int(parts[5]),
            }
            books.append(book)
    return books


def save_books(books):
    with open(FILENAME, "w", encoding="utf-8") as f:
        for b in books:
            f.write(f"{b['id']};{b['title']};{b['author']};{b['year']};{b['total']};{b['issued']}\n")


def free_count(book):
    return book["total"] - book["issued"]


def find_by_id(books, book_id):
    for b in books:
        if b["id"] == book_id:
            return b
    return None


def next_id(books):
    if not books:
        return 1
    return max(b["id"] for b in books) + 1


def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")


def input_non_negative_int(prompt):
    while True:
        v = input_int(prompt)
        if v < 0:
            print("Ошибка: число не может быть отрицательным.")
        else:
            return v


def input_year(prompt):
    while True:
        y = input_int(prompt)
        if y < MIN_YEAR or y > MAX_YEAR:
            print(f"Ошибка: год должен быть в диапазоне от {MIN_YEAR} до {MAX_YEAR}.")
        else:
            return y


def show_all(books):
    if not books:
        print("\nКаталог пуст.")
        return
    print(f"{'ID':<4}{'Название':<30}{'Автор':<25}{'Год':<6}{'Всего':<7}{'Выдано':<8}{'Свободно':<9}")
    for b in books:
        print(f"{b['id']:<4}{b['title'][:28]:<30}{b['author'][:23]:<25}"
              f"{b['year']:<6}{b['total']:<7}{b['issued']:<8}{free_count(b):<9}")


def add_book(books):
    print("\nДобавление книги")
    title = input("Название: ").strip()
    author = input("Автор: ").strip()
    year = input_year(f"Год ({MIN_YEAR}-{MAX_YEAR}): ")
    total = input_non_negative_int("Всего экземпляров: ")
    book = {
        "id": next_id(books),
        "title": title,
        "author": author,
        "year": year,
        "total": total,
        "issued": 0,
    }
    books.append(book)
    save_books(books)
    print(f"Книга добавлена (ID={book['id']}).")


def search(books):
    print("\nПоиск")
    q = input("Введите фрагмент названия или автора: ").strip().lower()
    if not q:
        print("Пустой запрос.")
        return
    found = [b for b in books
             if q in b["title"].lower() or q in b["author"].lower()]
    if not found:
        print("Ничего не найдено.")
        return
    print(f"\nНайдено {len(found)}:")
    for b in found:
        print(f"  ID={b['id']} | {b['title']} | {b['author']} | {b['year']} | "
              f"всего={b['total']} выдано={b['issued']} свободно={free_count(b)}")


def edit_book(books):
    print("\nИзменение книги")
    if not books:
        print("Каталог пуст.")
        return
    bid = input_int("ID книги для изменения: ")
    book = find_by_id(books, bid)
    if not book:
        print("Книга с таким ID не найдена.")
        return
    print(f"Текущее: {book}")
    print("Оставьте поле пустым, чтобы не менять.")
    t = input(f"Название [{book['title']}]: ").strip()
    if t:
        book["title"] = t
    a = input(f"Автор [{book['author']}]: ").strip()
    if a:
        book["author"] = a
    y = input(f"Год [{book['year']}] ({MIN_YEAR}-{MAX_YEAR}): ").strip()
    if y:
        try:
            new_year = int(y)
            if new_year < MIN_YEAR or new_year > MAX_YEAR:
                print(f"Некорректный год, оставлено старое значение (допустимо {MIN_YEAR}-{MAX_YEAR}).")
            else:
                book["year"] = new_year
        except ValueError:
            print("Некорректный год, оставлено старое значение.")
    tot = input(f"Всего экземпляров [{book['total']}]: ").strip()
    if tot:
        try:
            new_total = int(tot)
            if new_total < book["issued"]:
                print(f"Нельзя: уже выдано {book['issued']} экз., всего не может быть меньше.")
            elif new_total < 0:
                print("Нельзя: отрицательное значение.")
            else:
                book["total"] = new_total
        except ValueError:
            print("Некорректное число, оставлено старое значение.")
    save_books(books)
    print("Изменения сохранены.")


def delete_book(books):
    print("\nУдаление книги")
    if not books:
        print("Каталог пуст.")
        return
    bid = input_int("ID книги для удаления: ")
    book = find_by_id(books, bid)
    if not book:
        print("Книга с таким ID не найдена.")
        return
    print(f"Удаляемая книга: {book['title']} ({book['author']})")
    confirm = input("Подтвердить удаление? (y/n): ").strip().lower()
    if confirm == "y":
        books.remove(book)
        save_books(books)
        print("Книга удалена.")
    else:
        print("Отменено.")


def issue_book(books):
    print("\nВыдача экземпляров")
    if not books:
        print("Каталог пуст.")
        return
    bid = input_int("ID книги: ")
    book = find_by_id(books, bid)
    if not book:
        print("Книга с таким ID не найдена.")
        return
    free = free_count(book)
    print(f"Свободных экземпляров: {free}")
    if free <= 0:
        print("Нет свободных экземпляров.")
        return
    n = input_non_negative_int("Сколько выдать? ")
    if n == 0:
        print("Отменено.")
        return
    if n > free:
        print(f"Нельзя выдать {n}: свободно только {free}.")
        return
    book["issued"] += n
    save_books(books)
    print(f"Выдано {n} экз. Свободно осталось: {free_count(book)}.")


def return_book(books):
    print("\nВозврат экземпляров")
    if not books:
        print("Каталог пуст.")
        return
    bid = input_int("ID книги: ")
    book = find_by_id(books, bid)
    if not book:
        print("Книга с таким ID не найдена.")
        return
    print(f"Выдано сейчас: {book['issued']}")
    if book["issued"] <= 0:
        print("Все экземпляры уже в библиотеке.")
        return
    n = input_non_negative_int("Сколько возвращают? ")
    if n == 0:
        print("Отменено.")
        return
    if n > book["issued"]:
        print(f"Нельзя принять {n}: выдано только {book['issued']}.")
        return
    book["issued"] -= n
    save_books(books)
    print(f"Принято {n} экз. Выдано теперь: {book['issued']}.")


def statistics(books):
    print("\nСтатистика")
    names = len(books)
    total = sum(b["total"] for b in books)
    issued = sum(b["issued"] for b in books)
    free = total - issued
    print(f"Наименований: {names}")
    print(f"Всего экземпляров: {total}")
    print(f"Выдано: {issued}")
    print(f"Свободно: {free}")


def print_menu():
    print("БИБЛИОТЕКА")
    print("1. Показать все книги")
    print("2. Добавить книгу")
    print("3. Найти по фрагменту названия/автора")
    print("4. Изменить книгу")
    print("5. Удалить книгу")
    print("6. Выдать экземпляры")
    print("7. Принять возврат")
    print("8. Статистика")
    print("0. Выход")


def main():
    books = load_books()
    print(f"Загружено книг: {len(books)}")
    while True:
        print_menu()
        choice = input("Выбор: ").strip()
        match choice:
            case "1":
                show_all(books)
            case "2":
                add_book(books)
            case "3":
                search(books)
            case "4":
                edit_book(books)
            case "5":
                delete_book(books)
            case "6":
                issue_book(books)
            case "7":
                return_book(books)
            case "8":
                statistics(books)
            case "0":
                save_books(books)
                print("Каталог сохранён. До свидания!")
                break
            case _:
                print("Нет такого пункта меню.")


if __name__ == "__main__":
    main()