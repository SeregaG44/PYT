# 1 Напишіть функцію, яка отримує ім’я студента та виводить повідомлення:
# «You are welcome, [студент]»
# За замовчуванням, має бути ваше ім’я

# def get_name_student(name_student: str="Sergey") -> None:
#    print(f"«You are welcome, {name_student}»")


# get_name_student(name_student = "Sergey" )


# 2 Напишіть функцію, яка отримує два числа як параметри та тип операції,
# що з ними можна зробити:
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
# За замовчуванням add

# def calculate(a: float, b: float, operation = "add") -> float | None:
#    if operation == "add":
#        return  a + b
#    if operation == "diff":
#        return  a - b
#    if operation == "mult":
#        return a * b

#    else:
#        print("помилка")
#        return None


# result = calculate(5, 3, operation = "add")
# print(result)


# 3 Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
# Виведіть кожному гостю повідомлення:
# «[ім’я], you are invited to [назва свята]»
# Якщо гостей немає, то потрібно вивести No guests


def get_guests(holidays, guests: list[str] | None = None):
    if not guests:
        print("No guests")
    for guest in guests:
        print(f"{guest}, you are invited to {holidays}")


get_guests(holidays="Різдво", guests=["Наталья", "Марія"])
