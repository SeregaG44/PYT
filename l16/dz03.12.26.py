# 1 Напишіть гру «Wordy». Є загадане комп’ютером слово з 5-ти літер,
# здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді після чого показується статистика:
# ● скільки літер правильні і стоять в правильному місці
# ● скільки літер правильні, але стоять в неправильному місці
# Гра продовжується поки користувач не вгадає слово, або не введе END(в цьому
# випадку показати загадане слово.

import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадково слова зі списку
secret_word = random.choice(words)

while True:
    guess = input("Введіть слово з 5 літер (або END для виходу): ").strip().lower()
    if guess == "end":
        print("Вихід. Загадане слово: {secret_word}")
        break

    if len(guess) != 5:
        print("лово складається з 5 літер")
        continue

    if guess == secret_word:
        print(f"Ви вгадали слово: {secret_word}")
        break

    exact = 0
    for i in range(5):
        if guess[i] == secret_word[i]:
            exact += 1

    secret_left = []
    guess_left = []
    for i in range(5):
        if guess[i] != secret_word[i]:
            secret_left.append(secret_word[i])
            guess_left.append(guess[i])

    misplaced = 0
    for ch in guess_left:
        if ch in secret_left:
            misplaced += 1
            secret_left.remove(ch)

    print(f"Правильні літери на правильному місці: {exact}")
    print(f"Правильні літери на неправильному місці: {misplaced}")
