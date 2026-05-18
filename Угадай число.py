import random  # нужен чтобы генерировать случайное число


def show_rules():
    print("Игра 'Угадай число'")
    print("Компьютер загадывает число от 1 до 100")
    print("У вас 7 попыток. После каждой — подсказка.")
    print("После 4-й попытки будет дополнительная подсказка с диапазоном.")
    print()


def play_game():
    # загадываем случайное число
    secret = random.randint(1, 100)

    max_tries = 7
    tries = 0

    while tries < max_tries:
        left = max_tries - tries
        print(f"Осталось попыток: {left}")

        # после 4 неудачных попыток даём подсказку про диапазон
        if tries == 4:
            if secret <= 50:
                print("Подсказка: число в диапазоне от 1 до 50")
            else:
                print("Подсказка: число в диапазоне от 51 до 100")

        user_input = input("Ваш вариант: ")

        # проверяем что ввели число
        try:
            guess = int(user_input)
        except ValueError:
            print("Нужно ввести число, а не текст.\n")
            continue  # не тратим попытку

        # проверяем диапазон
        if guess < 1 or guess > 100:
            print("Число должно быть от 1 до 100.\n")
            continue  # тоже не тратим попытку

        tries += 1  # только корректный ввод тратит попытку

        if guess == secret:
            print(f"\nПравильно! Загаданное число: {secret}")
            print(f"Угадали за {tries} попыток.")
            return True
        elif guess < secret:
            print("Слишком маленькое, пробуйте больше.\n")
        else:
            print("Слишком большое, пробуйте меньше.\n")

    # попытки кончились
    print(f"\nПопытки закончились. Загаданное число было {secret}.")
    return False


def main():
    show_rules()

    total = 0
    wins = 0

    while True:
        won = play_game()
        total += 1
        if won:
            wins += 1

        print(f"\nСтатистика: {wins} побед из {total} игр")
        print()

        again = input("Сыграть ещё раз? (да/нет): ").strip().lower()
        if again in ["да", "д", "yes", "y"]:
            print()
        else:
            print("Пока!")
            break


main()
