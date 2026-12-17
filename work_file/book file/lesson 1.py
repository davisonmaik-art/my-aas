books = []

def add_book():
    name = input("Название книги: ")
    author = input("Автор: ")
    year = input("Год: ")

    book = {
        "title": name,
        "author": author,
        "year": year
    }

    books.append(book)
    print("Книга добавлена!")


def show_books():
    for book in books:
        print(book)


def search_book():
    name = input("Название книги: ")

    for book in books:
        if book["title"] == name:
            print(book)
            return

    print("Книга не найдена!")


def delete_book():
    name = input("Название книги: ")

    for book in books:
        if book["title"] == name:
            books.remove(book)
            print("Книга удалена!")
            return

    print("Книга не найдена!")


while True:
    print("\n1. Добавить книгу")
    print("2. Показать книги")
    print("3. Найти книгу")
    print("4. Удалить книгу")
    print("5. Выход")

    x = input("Выберите: ")

    if x == "1":
        add_book()
    elif x == "2":
        show_books()
    elif x == "3":
        search_book()
    elif x == "4":
        delete_book()
    elif x == "5":
        break
    else:
        print("Ошибка!")