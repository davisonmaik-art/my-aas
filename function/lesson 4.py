#1
def sum_numbers(*args):
    return sum(args)

print(sum_numbers(1, 2, 3, 4, 5))

#2
def print_words(*args):
    print(", ".join(args))

print_words("Привет", "Python", "Мир")
