# # return
#
# def get_positive_number(prompt: str) -> int:
#     # на початку перевіряємо погані випадки
#     if prompt == "":
#         print("неможна передавати порожню підказку")
#         return -1
#
#     while True:
#         num = int(input(prompt))
#
#         if num > 0:
#             return num  # повертаємо результат, функція зупиняється
#
#         print("Число має бути додатнім")
#
#     print("Кінець")  # цей код ніколи не спрацює
#
#
# price = get_positive_number("")
# print(price)


# параметри за замовчуванням


def show_weather(city: str, day: int = 15) -> None:
    print(f"В місті {city}, {day} грудня, погода: йде сніг")


# show_weather("Черкаси", 15)
# # show_weather(15, "Черкаси")
#
# show_weather("Одеса")  # day = 15
# show_weather("Одеса", 20)  # day = 20
#
#
# text = "apple, banana, kiwi"
#
# words = text.split(", ")
# print(words)
#
# words = text.split()  # зазамовчуванням " "
# print(words)
#
# words = text.split(" ")
# print(words)


# # параметри без значення за замовчуванням мають бити першими
# def show_weather(day: int, city: str = "Полтава") -> None:
#     print(f"В місті {city}, {day} грудня, погода: йде сніг")
#
#
# # show_weather(10)
#
# # позиціфні та іменні параметри
#
# # show_weather(10, "Харків")  # позиційні параметри
# #
# # show_weather(day=17, city="Херсон")  # іменні параметри
# # show_weather(city="Херсон", day=17)
#
# # show_weather(17, city="Херсон")
# # #show_weather(city="Херсон", 17)  # позиційні мають бути пергими
#
#
# name = "John"
# surname = "Smith"
# age = 30
#
# print(name, surname, age, sep="---")


# значення за замовчуванням: списки

# списки не можуть бути значеннями за замовчуванням(змінний тип даних)
# def add_note(task: str, notes: list[str] = []) -> None:
#     #print(f"додаю завдання {task} до списку")
#     notes.append(task)
#     print(notes)
#
#
# tasks = ["Провести заннятя", "зайнятись спортом"]
# add_note("піти на прогулянку", tasks)
# print(tasks)
# #
# # add_note("перевірити дз", tasks)
# # print(tasks)
#
# add_note("Провести заннятя")
# add_note("зайнятись спортом")
# add_note("піти на прогулянку")
# add_note("перевірити дз")


def add_note(task: str, notes: list[str] = None) -> None:
    # перевірка чи використовувати список за замовчуванням
    if notes is None:  # is це як == але спеціально для None
        notes = []

    # print(f"додаю завдання {task} до списку")
    notes.append(task)
    print(notes)


add_note("Провести заннятя")
add_note("зайнятись спортом")
add_note("піти на прогулянку")
add_note("перевірити дз")
