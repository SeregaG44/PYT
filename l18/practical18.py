# 1 Напишіть функцію яка виводить на екран елементи списку,
# кожен на окремому рядку та з невеликим відступом(4 пробіли).
# Перед елементами списку треба ще вивести певну фразу
# Якщо список порожній, то просто вивести фразу: Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку

# def show_list(items: list, heading: str) -> None:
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


def show_options():  # показати меню
    print("1. показати плейлист")
    print("2. додати пісню(в кінець списку)")
    print("3. видалити пісню за назвою")
    print("4. знайти пісню за частиною назви")
    print("5. перемішати плейлист")
    print("6. показати плейлист в алфавітному порядку")
    print("7. вихід")
    print()


def show_playlist(playlist):  # 1. показати плейлист
    if not playlist:
        print("Список порожній")
        return
    for song in playlist:
        print(song)
    print()


def get_song(playlist):
    if not playlist:
        print("Список порожній")
        return

    playlist.sort()
    for song in playlist:
        print(song)
    print()


def add_song(playlist, song):  # 2. додати пісню(в кінець списку)
    title = song.strip().lower()
    if not title:
        print("Назва пісні не може бути порожньою.")
        return
    if title in playlist:
        print(f"{title} вже є у списку")
        return

    playlist.append(title)
    print(f"{title} додано до списку")
    print()


def remove_song(playlist, song):  # 3. видалити пісню за назвою
    title = song.strip().lower()
    if not title:
        print("Назва пісні не може бути порожньою.")
        return
    if title not in playlist:
        print(f"{title} немає у списку")
        return

    playlist.remove(title)
    print(f"{title} видалено зі списку")
    print()


def find_songs(playlist, part):  # 4. знайти пісню за частиною назви
    if not playlist:
        print("Список порожній")
        return

    query = part.strip().lower()
    if not query:
        print("Пошуковий запит не може бути порожнім.")
        return

    found = False
    for song in playlist:
        if query in song.lower():
            print(f"Play {song}")
            found = True
    print()

    if not found:
        print(f"{query} не має в списку")


def shuffle_playlist(playlist):  # 5. перемішати плейлист
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")
    print()


playlist = [
    "Bohemian Rhapsody - Queen",
    "Blinding Lights - The Weeknd",
    "Shape of You - Ed Sheeran",
    "Numb - Linkin Park",
    "Believer - Imagine Dragons",
    "Smells Like Teen Spirit - Nirvana",
    "Billie Jean - Michael Jackson",
    "Lose Yourself - Eminem",
]
while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()

    if choice == "1":
        show_playlist(playlist)

    elif choice == "2":
        song = input("Введіть назву пісні: ")
        add_song(playlist, song)

    elif choice == "3":
        song = input("Введіть назву пісні: ")
        remove_song(playlist, song)

    elif choice == "4":
        part = input("Введіть назву пісні: ")
        find_songs(playlist, part)

    elif choice == "5":
        shuffle_playlist(playlist)

    elif choice == "6":
        get_song(playlist)
        print("Вихід")

    elif choice == "7":
        print("Вихід")
        break

    else:
        print("Невідама команда меню, оберіть (1-6)")
        print()
