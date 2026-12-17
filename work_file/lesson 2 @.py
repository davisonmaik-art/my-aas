import json

# Загрузка книг
def load_books():
    try:
        with open("books.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []


# Сохранение книг
def save_books(books):
    with open("books.json", "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


# Добавление книги
def add_book(books):
    title = input("Название книги: ")
    author = input("Автор: ")

    try:
        year = int(input("Год издания: "))
    except ValueError:
        print("Ошибка! Введите год числом.")
        return

    book = {
        "title": title,
        "author": author,
        "year": year
    }

    books.append(book)
    save_books(books)

    print("Книга добавлена!")


# Удаление книги
def remove_book(books):
    title = input("Введите название книги: ")

    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            save_books(books)
            print("Книга удалена!")
            return

    print("Книга не найдена!")


# Поиск книги
def search_book(books):
    name = input("Введите название или автора: ")

    for book in books:
        if name.lower() in book["title"].lower() or name.lower() in book["author"].lower():
            print(book)

# Просмотр всех книг
def show_books(books):
    if len(books) == 0:
        print("Библиотека пустая!")
    else:
        for book in books:
            print("----------------")
            print("Название:", book["title"])
            print("Автор:", book["author"])
            print("Год:", book["year"])


# Главная программа
books = load_books()

while True:
    print("\n===== БИБЛИОТЕКА =====")
    print("1. Добавить книгу")
    print("2. Удалить книгу")
    print("3. Найти книгу")
    print("4. Показать все книги")
    print("5. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        add_book(books)

    elif choice == "2":
        remove_book(books)

    elif choice == "3":
        search_book(books)

    elif choice == "4":
        show_books(books)

    elif choice == "5":
        print("Программа завершена!")
        break

    else:
        print("Неправильный выбор!")