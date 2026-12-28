# локальна та глобальна область пам'яті

DEFAULT_NAME = "ITStep"

# def add(a, b):
#     result = a + b   # локальна змінна
#     print(f"{result = }")
#     return result
#
#
# result = 10  # глобальна змінна
# total = add(2, 3)
# print(f"{total = }")
# print(f"{result = }")


# def calculate():
#     secret = 42
#     return secret * 2
#
#
# calculate()
# print(secret)  # Помилка!


# def calculate():
#     print(DEFAULT_NAME)
#
#
# secret = 10
# calculate()


# # вказати типи даних параметрів та результату
#
# def divide(a: int, b: int) -> float:
#     return a / b
#
#
# def add(a: int, b: int) -> int:
#     return a + b
#
#
# res = divide(10.5, 3)
# print(res)
#
# res = add("hello", ", world")
# print(res)


# робота з списками

# list[str] - список з рядками
#
# def show_len(items: list[str]) -> None:
#     # додати новий пристрій
#     items.append("phone")
#
#     length = len(items)
#
#     print(f"Кількість елементів: {length}")
#
#
# products = ["TV", "computer"]
# show_len(products)
#
# print(f"{products = }")

# list -- змінювальний тип даних
# int float str bool -- не змінювальний тип

# def change_num(num: int):
#     num += 1
#
#
# res = 10
# change_num(res)
# print(f"{res = }")


# список оцінок


# додати нову оцінку
def add_grade(grades: list[int]) -> None:
    grade = int(input("Введіть оцінку: "))

    grades.append(grade)


# видалити стару оцінку
def remove_grade(grades: list[int]) -> None:
    grades.pop(0)  # перша оцінка найстаріша


# знайти середню оцінку
def get_average(grades: list[int]) -> float:
    total = sum(grades)
    count = len(grades)

    return total / count


student_grades = [12, 12, 8, 12]

add_grade(student_grades)
print(student_grades)

remove_grade(student_grades)
print(student_grades)

average_grade = get_average(student_grades)
print(student_grades)
print(average_grade)
