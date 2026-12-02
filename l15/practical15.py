# 1 Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

# colors = ["black", "yellow", "blue"]

# for color in colors:
#    print(color)

# for color in colors:
#    if color[0] == "b":
#        print(f"кольори які починаються на b: {color}")

# for color in colors:
#    if len(color) > 4:
#        print(f"більше 5-ти літер: {color}")

# colors.append("red")
# colors.append("green")
# colors.append("purple")

# print(f"Додані кольори red, green, purple: {colors}")

# upper_colors = []

# for color in colors:
#    upper_colors.append(color.upper())

# print(f"Усі слова в списку upper: {upper_colors}")

# new_colors = []
# for color in colors:
#    if color != "blue":
#        new_colors.append(color)

# print(f"Без blue: {new_colors}")

# colors.sort()

# print(f"В алфавітному порядку: {colors}")

# for i in range(len(colors)):
#    print(f"{i + 1}: {colors[i]}")


# 2 Користувач вводить слова через пропуск. Потрібно до кожного слова
# добавити ** на початку та в кінці і вивести результат через кому.
# Приклад: **яблуко**, **груша**, **персик**


# text = input("Введіть слова: ").split()
# words = []

# for word in text:
#    words.append(f"**{word}**")

# print(", ".join(words))


# 3 Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести відповідну ціну.

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]

# product = input("Введіть назву товару: ")

# if product in products:
#    ind = products.index(product)
#    price = prices[ind]
#    print(f"Ціна товару {product}: {price} грн")
# else:
#    print("Такого товару немає в списку.")


# 4 На основі попереднього завдання створіть консольну програму магазину. Функціонал:
# ● додати товар до кошика
# ● видалити товар з кошика
# ● вивести загальну ціну
# ● очистити кошик
# ● добавити новий товар у магазин
# ● вихід
# Для цього створіть список counts де зберігатимуться кількості
# відповідних товарів у кошику

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
# counts = [0] * len(products)

# print("1 - Додати товар у кошик")
# print("2 - Видалити товар")
# print("3 - Вивести загальну суму")
# print("4 - Очістити кошик")
# print("5 - Добавити новий товар у магазин")
# print("6 - Вихід")

# while True:
#    menu = int(input("Виберіть команду (1-6): "))

#    if menu == 6:
#        print("До зустрічі!")
#        break

#    elif menu == 5:
#        prod = input("Введіть назву нового товару: ").strip().lower()
#        products.append(prod)
#        pric = float(input("Введіть ціну товару: "))
#        prices.append(pric)
#        counts.append(0)
#        print(f"Додан товар: {prod}, По ціні: {pric}")

#    elif menu == 1:
#        product = input("Введіть назву товару: ").strip().lower()
#        if product in products:
#            ind = products.index(product)
#            qty_str = int(input("Введіть кількість: "))
#            if qty_str > 0:
#                counts[ind] += qty_str
#                print(f"Додано {product}: {qty_str} шт")
#            else:
#                print("Кількість має бути більше 0")
#        else:
#            print("Такого товару немає в магазині.")

#    elif menu == 2:
#        product = input("Введіть назву товару: ").strip().lower()
#        if product in products:
#            ind = products.index(product)
#            if counts[ind] == 0:
#                print("Цього товару немає в кошику.")

#            else:
#                qty_str = int(input("Скільки прибрати: "))
#                if qty_str <= 0:
#                    print("Кількість має бути більше 0")


#                elif qty_str >= counts[ind]:
#                    counts[ind] = 0
#                    print(f"Товар '{product}' повністю прибрано з кошика.")

#                else:
#                    counts[ind] -= qty_str
#                    print(f"Прибрано {qty_str} шт, залишилось у кошику {counts[ind]}")

#        else:
#            print("Такого товару немає в магазині.")

#    elif menu == 3:
#        total = 0
#        for i in range(len(counts)):
#            total += counts[i] * prices[i]
#        print(f"Загальна сума кошика: {total:.2f} грн")

#    elif menu == 4:
#        for i in range(len(counts)):
#            counts[i] = 0
#        print("Кошик очищено.")

#    else:
#        print("Такої команди немає")
#        continue


# 5 У героя відомої гри є стати: сила, мудрість, інтелект,
# харизма та спритність.
# Напишіть програму, де користувач буде мати змогу підвищити
# один стат який він сам обере від 5 до 10 значень випадково.
# Виведіть нові стати.

# import random

# назви статів
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]

# значення статів, на початку 0
# stats = [0] * len(STAT_NAMES)

# назва стату для підвищення
# chosen_stat = input("\nОберіть характеристику для покращення: ")

# випадкове число від 5 до 10
# bonus = random.randint(5, 10)

# if chosen_stat in STAT_NAMES:
#    idx = STAT_NAMES.index(chosen_stat)
#    stats[idx] += bonus
#    print()
#    print(f"{chosen_stat} Збільшено на {bonus}")

# print()
# print("Нові характеристики:")
# for i in range(len(STAT_NAMES)):
#    print(f"{STAT_NAMES[i]}: {stats[i]}")


# 6 Надайте користувачеві можливість використовувати скіли.
# Кожен скіл використовує певну кількість статів. Якщо статів недостатньо
# , виводиться відповідне повідомлення
# Реалізуйте такий функціонал:
# ● Подивитися свої стати у форматі назва – число
# ● Збільшити значення стату(попередня задача)
# ● Переглянути список скілів
# ● Переглянути кількість потрібних статів для певного скіла.
# ● Застосувати скіл
# Приклад скілів та кількість статів(числа написані в тому ж
# порядку як і в stat_names)

import random

STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]

skills_names = ["fireball", "lightning", "silence"]
skills_costs = [
    [12, 15, 28, 10, 5],  # fireball
    [7, 13, 15, 30, 10],  # lightning
    [23, 10, 12, 7, 18],  # silence
]
stats = [0] * len(STAT_NAMES)

while True:
    print("1 - Подивитися стати")
    print("2 - Збільшити значення стату")
    print("3 - Переглянути список скілів")
    print("4 - Переглянути стат для певного скіла")
    print("5 - Застосувати скіл")
    print("6 - Вихід")

    menu = int(input("Введіть команду (1-6): "))

    if menu == 1:
        for i in range(len(STAT_NAMES)):
            print(f"{STAT_NAMES[i]} - {stats[i]}")
        print()

    elif menu == 2:
        print("Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity")
        chosen_stat = input("\nОберіть характеристику для покращення: ")
        bonus = random.randint(5, 10)
        if chosen_stat in STAT_NAMES:
            idx = STAT_NAMES.index(chosen_stat)
            stats[idx] += bonus
            print()
            print(f"{chosen_stat} Збільшено на {bonus}")
            print()
            print("Нові стати:")
            for i in range(len(STAT_NAMES)):
                print(f"{STAT_NAMES[i]}: {stats[i]}")
            print()

    elif menu == 3:
        for i in range(len(skills_names)):
            print(f"{i + 1} - {skills_names[i]}")
        print()

    elif menu == 4:
        print("fireball", "lightning", "silence")
        skills_name = input("Введіть назву скіла: ")
        if skills_name in skills_names:
            s_idx = skills_names.index(skills_name)
            req = skills_costs[s_idx]
            for i in range(len(STAT_NAMES)):
                print(f"{STAT_NAMES[i]} - {req[i]}")
            print()

    elif menu == 5:
        print("fireball", "lightning", "silence")
        skills_name = input("Введіть назву скіла: ")
        if skills_name in skills_names:
            s_idx = skills_names.index(skills_name)
            req = skills_costs[s_idx]

            matched = 0
            for i in range(len(STAT_NAMES)):
                if stats[i] >= req[i]:
                    matched += 1
            if matched == len(STAT_NAMES):
                print(f"{skills_name} застосовано")
                print()

            else:
                print("Недостатньо статів")
            print()

        else:
            print("Такого скіла немає")
        print()

    elif menu == 5:
        print("Вихід")
        break

    else:
        print("Невідома команда")
        print()
