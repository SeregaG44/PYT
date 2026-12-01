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

colors = ["black", "yellow", "blue"]

for color in colors:
    print(color)

for color in colors:
    if color[0] == "b":
        print(f"кольори які починаються на b: {color}")

for color in colors:
    if len(color) > 4:
        print(f"більше 5-ти літер: {color}")
