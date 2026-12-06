#

# items = []
#
# for items in items:
#     pass
#
#
# for i in range(len(items)):
#     pass
#
# items[20]


# # введення даних(рефакторинг коду)
# words = input("")
# words = words.split(", ")
#
# for word in words:
#     if word.isalpha():
#         print()
#
#     else:
#         for ch in word:
#             if not ch.isalpha():
#                 print()
#
#     print()

# Реалізуйте гру "Шибениця".
# Гра працює так:
#
# Гравець повинен вгадати загадане слово по буквах.
# На початку гри загадане слово замінюється на підкреслення
# (наприклад, ____ для слова "code").

# Гравець вводить одну букву за раз:
# Якщо буква є в слові, вона відкривається у відповідних позиціях
#
# Реалізуйте такий функціонал:
# * Користувачу показується слово
#     з символами _ та відгаданими буквами
#
# * Якщо користувач ввів не букву,
#     виводиться відповідне повідомлення
#
# * Якщо користувач ввів використану букву,
#     виводиться відповідне повідомлення.

secret_word = "wikipedia"

# змінні для роботи
used_letters = []  # список вже введиних користувачем літер
hidden_letters = ["_"] * len(secret_word)
trials = 10  # кількість спроб

# гра
while True:
    # показати слово з прихованими літерами
    print("".join(hidden_letters))

    # користувач вводить літеру
    guess_letter = input("Введіть ваша варіант літери: ")

    # нормалізаці
    guess_letter = guess_letter.lower()
    guess_letter = guess_letter.strip()  # позбутись лишніх пропусків

    # перевірки
    # не літера
    if not guess_letter.isalpha():
        print("Ви ввели не літеру")
        continue

    # літера має бути лише одна
    if len(guess_letter) != 1:
        print("треба ввести одну літеру")
        continue

    # літера була раніше
    if guess_letter in used_letters:
        print("ця літера вже була раніше")
        continue

    # додаємо до вже використаних літер
    used_letters.append(guess_letter)

    # перевірка чи користувач вгадав літеру
    if guess_letter in secret_word:
        for i in range(len(secret_word)):
            if secret_word[i] == guess_letter:
                hidden_letters[i] = guess_letter

    else:
        trials -= 1

        # перевірка чи залишились спроби
        if trials == 0:
            print("Ви використали всі спроби")
            print(f"Загадане слово -- {secret_word}")
            break

        print("цієї літери немає в слові")
        print(f"у вас залишилось {trials} спроб")

    # перевірка чи виграли
    if "_" not in hidden_letters:
        print("Ви перемогли")
        break
