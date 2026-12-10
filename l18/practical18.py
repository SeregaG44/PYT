# 1 Напишіть функцію яка виводить на екран елементи списку,
# кожен на окремому рядку та з невеликим відступом(4 пробіли).
# Перед елементами списку треба ще вивести певну фразу
# Якщо список порожній, то просто вивести фразу: Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку

# def show_list(items, heading):
#    for item in items:
#        print(heading, item)

#    if not items:
#        print("Список порожній")
#        return


# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика: ")


# 2 Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру


def find_names(names, letter):
    correct_names = []

    for name in names:
        if name[0].lower() == letter.lower():
            correct_names.append(name)

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
filtered_names = find_names(names, "а")

print(filtered_names)
