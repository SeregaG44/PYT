import random


def get_target_number() -> int:
    """
    Генерує випадкове число від 1 до 100, яке повинен
    вгадати користувач у грі

    :return:
        int -- згенероване число
    """
    num = random.randint(1, 100)
    return num


def get_user_number() -> int:
    """
    Просить користувача ввести число,
    Якщо користувач вводить не число то попереджає
    про це та просить повторити спробу

    :return:
       int -- число введене користувачем
    """
    while True:
        num = input("Введіть число: ")

        if not num.isdigit():
            print("Ви ввели не число")
            continue

        return int(num)


def give_hint(
    target_num: int,
    user_number: int,
) -> bool:
    """
    Порівнює число від користувача із загаданим комп'ютером
    та дає підказку більше або менше

    Також повертає результат чи користувач вгадав

    :param target_num: int -- число загадане комп'ютером
                            (див get_target_number)
    :param user_number: int -- число від користувача

    :return:
        bool -- True якщо користувач вгадав загадане число
    """

    if user_number > target_num:
        print("Менше")
        return False

    elif user_number < target_num:
        print("Більше")
        return False

    else:
        return True


def main() -> None:
    """
    Основна функція яка запускає гру Вгадай число

    * генерує випадкове число
    * запитує користувача його варінти та дає підказки

    гра закінчується коли користувач вгадав число
    """
    target_num = get_target_number()
    print(f"{target_num = }")

    while True:
        user_num = get_user_number()

        is_win = give_hint(target_num, user_num)

        if is_win:
            print("Вітаю ви вгадали")
            break


main()
