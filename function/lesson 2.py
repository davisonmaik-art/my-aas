# def add(a,b):
#     return a+b
# print(add(3,4))
# def subtract(a,b):
#     return a-b
# print(subtract(3,4))
# def multiply(a,b):
#     return a*b
# print(multiply(3,4))
# def divide(a,b):
#     return a/b
# print(divide(3,4))
#
# #
#
# def square(n):
#     return n**2
# print(square(5))


# def check_number(n):
#     if n > 0:
#         print('Положительное')
#     elif n < 0:
#         print('Отрицательное')
#     elif n == 0:
#         print('nol')
#
# a = int(input())
# check_number(a)
#


def greet_by_time(hour):
    if hour >= 5 or hour <= 11:
        print('Добрый утро')
    elif hour >= 12 or hour <= 18:
        print('Добрый ден')
    elif hour >= 18 or hour <= 23:
        print('Добрый вечер')
    elif hour >= 23 or hour <= 4:
        print('Добрый ночи')


a = int(input())
greet_by_time(a)
