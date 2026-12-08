# 1 Напишіть функцію яка виводить на екран цитати(на трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази

# def greeting(text):
#    print(text)


# text1 = "“Don't let the noise of others' opinions"
# text2 = "drown out your own inner voice.”"
# text3 = "                               Steve Job"

# greeting(text1)
# greeting(text2)
# greeting(text3)


# 2 Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки


# def calculate_delivery(order_price):
#    if order_price >= 1000:
#        result = 0

#    else:
#        result = 80

#    return result


# delivery = calculate_delivery(1500)
# print(delivery)


# 3 Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач

# def get_positive_number(prompt):
#    while True:
#        number = int(input(prompt))
#        if number > 0:
#            return number

#        else:
#            print("Введіть додатнє число")


# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)


# 4 Використовуючи функції з завдання 2 та завдання 3, напишіть таку програму
# Користувач вводить вартість замовлення(якщо число від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def calculate_delivery(prompt):
    while True:
        order_price = int(input(prompt))
        if order_price < 0:
            print("Введіть додатнє число")
            continue
        if order_price >= 1000:
            delivery_price = 0
        else:
            delivery_price = 80
        return order_price, delivery_price


order_price, delivery_price = calculate_delivery("Введіть вартість замовлення: ")
print(
    f"Ціна доставки = {delivery_price}, Загальна ціна до сплати"
    f" {order_price + delivery_price}"
)
