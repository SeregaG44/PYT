# 1 Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates


# def greeting():
#        print("“Don't compare yourself with anyone in this world…")
#        print("if you do so, you are insulting yourself.”")
#        print("                                         Bill Gates")


# greeting()


# 2 Напишіть функцію, яка відображає пустий(лише межі) або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим

# def draw_square(length, symbol, is_full):
#    if length <= 0:
#        return

#    for row in range(length):
#        if is_full or row == 0 or row == length - 1:
#            print(symbol * length)

#        else:
#            if length == 1:
#                print(symbol)
#            else:
#                print(symbol + " " * (length - 2) + symbol)


# draw_square(5, "#", True)
# print()
# draw_square(5, "#", False)


# 3 У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# 3. вихід


def get_positive_int(prompt):
    while True:
        value = int(input(prompt))
        if value > 0:
            return value
        print("Введіть додатнє ціле число.")


def show_prices():
    print("Еспресо – 60 грн")
    print("Американо – 75 грн")
    print("Капучино – 90 грн")
    print("Латте – 100 грн")
    print()


def calculate_coffee_order(int, str):
    if str == "еспресо":
        price = 60
    elif str == "американо":
        price = 75
    elif str == "капучино":
        price = 90
    elif str == "латте":
        price = 100
    else:
        return 0

    return price * int


while True:
    print("1. показати меню")
    print("2. замовити каву")
    print("3. вихід")
    print()
    menu = int(input("Виберіть пункт меню (1-3): "))
    if menu == 1:
        show_prices()

    elif menu == 2:
        coffee_name = (
            input("Яку каву бажаєте (еспресо, американо, капучино, латте): ")
            .strip()
            .lower()
        )
        cups_count = get_positive_int("Скільки чашок? ")
        total_price = calculate_coffee_order(cups_count, coffee_name)

        if total_price == 0:
            print("Такого напою немає в меню.")
        else:
            print(f"Вартість замовлення: {total_price} грн")

    elif menu == 3:
        print("Вихід")
        break
    else:
        print("Невірний пунк меню, оберіть (1-3)")
