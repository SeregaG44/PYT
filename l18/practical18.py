# 1 Напишіть функцію яка виводить на екран елементи списку,
# кожен на окремому рядку та з невеликим відступом(4 пробіли).
# Перед елементами списку треба ще вивести певну фразу
# Якщо список порожній, то просто вивести фразу: Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку

# def show_list(items, heading):
#    if not items:
#        print("Список порожній")
#        return

#    print(heading)
#    for item in items:
#        print(f"    {item}")


# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика: ")


# 2 Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру

# def find_names(names, letter):
#    correct_names = []

#    for name in names:
#        if name[0].lower() == letter.lower():
#            correct_names.append(name)

#    return correct_names


# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")

# print(filtered_names)


# 3 Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції


# def remove_grade(list_elements: list[str], elements_remove: str):
#    if elements_remove in list_elements:
#        list_elements.remove(elements_remove)


# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# remove_grade(names, "Марія")

# print(names)


# 4 Напишіть програму для плейлисту
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід

import random


def show_options():
    print("1. показати плейлист")
    print("2. додати пісню(в кінець списку)")
    print("3. видалити пісню за назвою")
    print("4. знайти пісню за частиною назви")
    print("5. перемішати плейлист")
    print("6. вихід")
    print()


def show_playlist(playlist):
    if not playlist:
        print("Список порожній")
        return
    for song in playlist:
        print(song)


def get_song():
    pass


def add_song(playlist, song):
    pass


def remove_song(playlist, song):
    pass


def find_songs(playlist, part):
    pass


def shuffle_playlist(playlist):
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")


playlist = ["1", "2", "3", "4"]

while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()
