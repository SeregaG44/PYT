# функції


# оголошення функції
# def ім'я_функції():
#     код функції

# def greeting():
#     print("Hello")
#     print("How are you?")
#
#
# # виклик функції
# greeting()
# greeting()
# greeting()


# # параметри функції
#
# def greeting(name):
#     print(f"{name = }")
#     print(f"Hello, {name}")
#     print("How are you?")
#
#
# # виклик функції
# name = "John"
# greeting(name)
#
# greeting("Mary")
#
# user = "Anna"
# greeting(user)  # не обов'язково має співпадати


# функція для обрахунку сума чисел

# def add(num1, num2):
#     result = num1 + num2
#
#     print(f"{num1 = }")
#     print(f"{num2 = }")
#     print(f"Сума: {result}")
#     print()
#
#
# add(2, 3)
#
# total = 10
# bonus = 5
# add(total, bonus)


# #
def greeting(name, age):
    print(f"Hello, {name}")
    print(f"{age} yrs")


#
#
# greeting("John", 46)
#
# greeting(46, "John")
#
# user = "Mary"
# user_age = 37
# greeting(user, user_age)


# # результат функції
#
# def add(num1, num2):
#     result = num1 + num2
#
#     return result
#
#
# # змінна = ім'я функції(параметри)
#
# result = add(2, 13)
# print(result)
#
# total = add(2, 13)
# print(total)


# # функція яка запитує ім'я
#
# def get_name():
#     while True:
#         name = input("Введіть ім'я: ")
#
#         # перевірки
#         if len(name) == 0:
#             print("Ім'я не може бути порожнім")
#             continue
#
#         if name.isalpha():
#             break
#
#     return name
#
#
# #
# age = int(input("Введіть свій вік: "))
# name = get_name()
#
# greeting(name, age)


def add(num1, num2, show):
    # якщо show - True, показуємо роботу функції

    if show:
        print("В середині функції add")
        print(f"{num1 = }")
        print(f"{num2 = }")
        print()

    result = num1 + num2
    return result


total = add(10, 20, True)
print(total)
