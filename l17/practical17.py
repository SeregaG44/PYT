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


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0

    else:
        result = 80

    return result


delivery = calculate_delivery(1500)
print(delivery)
