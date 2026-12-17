
# try:
#     while True:
#         print('s')
# except KeyboardInterrupt:
#     print('презашла ручная остановка')

# a = int(input())
# b = int(input())
# c = input('sim')
# if c == '+':
#     print(a + b)
# elif c == '-':
#     print(a - b)
# elif c == '//':
#       print(a // b)
#     except ZeroDivisionError:
#          print('Неправильный оперфция')
# elif c == '*':
#       print(a * b)
# else:
#       print ('Erorr')


# fruits = ["яблоко", "банан", "апельсин", "груша", "киви"]
#
# try:
#     index = int(input("Введи индекс фрукта: "))
#     print(fruits[index])
#
# except IndexError:
#     print("Ты куда лезешь, такого индекса нет!")
#
# except ValueError:
#     print("Пиши нормальный номер, не буквы!")



a = {
    'aplle': 'яблоко',
    'banan': 'банан',
    'book' : 'книга',
    'hello' : 'привет',
    'water' : 'вода'
}



word = input('Водите английский слова')
for i, j in a.items():
    try:
        if word == i:
            print(j)
            break
        elif word != i:
            print('Такого слова нет в словаре брать!')
            break
    except KeyError:
        print('Такого слова нет в словаре брать!')