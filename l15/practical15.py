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

# colors = ["black", "yellow", "blue"]

# for color in colors:
#    print(color)

# for color in colors:
#    if color[0] == "b":
#        print(f"кольори які починаються на b: {color}")

# for color in colors:
#    if len(color) > 4:
#        print(f"більше 5-ти літер: {color}")

# colors.append("red")
# colors.append("green")
# colors.append("purple")

# print(f"Додані кольори red, green, purple: {colors}")

# upper_colors = []

# for color in colors:
#    upper_colors.append(color.upper())

# print(f"Усі слова в списку upper: {upper_colors}")

# new_colors = []
# for color in colors:
#    if color != "blue":
#        new_colors.append(color)

# print(f"Без blue: {new_colors}")

# colors.sort()

# print(f"В алфавітному порядку: {colors}")

# for i in range(len(colors)):
#    print(f"{i + 1}: {colors[i]}")


# 2 Користувач вводить слова через пропуск. Потрібно до кожного слова
# добавити ** на початку та в кінці і вивести результат через кому.
# Приклад: **яблуко**, **груша**, **персик**


text = input("Введіть слова: ").split()
words = []

for word in text:
    words.append(f"**{word}**")

print(words)
