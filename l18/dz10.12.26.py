# 1
# Напишіть програму менеджера витрат
# Функціонал:
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне число
# 5. вихід
# Для кожного пункту(окрім виходу) напишіть відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


def show_options():
    print("1. показати всі витрати(лише числа)")
    print("2. додати нову витрату")
    print("3. показати найбільшу витрату")
    print("4. показати відсоток витрат більших за певне число")
    print("5. вихід")
    print()


def get_positive_number(prompt="Введіть число: "):
    while True:
        num = int(input(prompt))
        if num <= 0:
            print("Число має буди додатним")
        else:
            print(f"Ви внесли число {num}")
            return num
        print()


def show_list_expenses(list_expenses):  # 1 витрати
    if not list_expenses:
        print("Список порожній")
        return
    for expense in list_expenses:
        print(expense)
    print()


def add_expenses(list_expenses: list[int], expense: int):  # 2 додати нову витрату
    if not expense:
        print("Витрата не може бути порожньою")
        return

    list_expenses.append(expense)
    print(f"{expense} додано до списку")
    print()


def max_expenses(list_expenses):  # 3. показати найбільшу витрату
    if not list_expenses:
        print("Список порожній")
        print()
        return
    print(max(list_expenses))
    print()


def percentage_above_threshold(
    list_expenses,
):  # 4. показати відсоток витрат більших за певне число
    if not list_expenses:
        print("Список порожній")
        return

    limit = get_positive_number("Введіть число: ")
    above = [x for x in list_expenses if x > limit]
    percent = len(above) / len(list_expenses) * 100
    print(f"{percent:.1f}% витрат більші за {limit}")
    print()


list_expenses = [500, 200, 300, 800, 950, 1050, 150]
while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()
    if choice == "1":
        show_list_expenses(list_expenses)

    elif choice == "2":
        expense = int(input("Введіть нову витрату: "))
        add_expenses(list_expenses, expense)

    elif choice == "3":
        max_expenses(list_expenses)

    elif choice == "4":
        percentage_above_threshold(list_expenses)

    elif choice == "5":
        print("Вихід")
        break

    else:
        print("Невідама команда меню, оберіть (1-6)")
        print()
