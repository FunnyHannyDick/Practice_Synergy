import math  # math нужен для того чтобы нормально считать факториал больших чисел.


def factorial(n):
    # использую math.factorial — он требуется для очень больших чисел.
    # хотя и можно было бы написать свой цикл, но math.factorial быстрее и лучше.
    return math.factorial(n)


def main():
    print("Программа считывае факториал числа")
    print("Факториал — это перемножение всех чисел от 1 до N, например 5! = 120")
    print()

    while True:
        user_input = input("Введите положительное целое число: ")

        # пробую преобразовать ввод в число
        # если пользователь написал текст — пойдет ошибка ValueError
        try:
            number = int(user_input)
        except ValueError:
            print("Это не число. Попробуй снова.\n")
            continue

        # проверяем что число не отрицательное
        if number < 0:
            print("Число должно быть положительным. Попробуйте ещё раз.\n")
            continue

        # всё Ок — считаем и выводим результат
        result = factorial(number)
        print(f"\nРезультат: {number}! = {result}\n")
        break


main()
