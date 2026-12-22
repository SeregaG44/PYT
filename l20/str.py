# 2 Використовуючи модуль з попереднього завдання, в новому файлі напишіть таку функцію
# Параметри: str – текст від користувача
# Функція повинна видалити всі знаки пунктуації, вивести на екран кількість
# голосних літер та чи є текст паліндромом

from string_utils import count_vowels, palindrom, remove_punctuation


def analyze_text(text: str) -> str:
    cleaned_text = remove_punctuation(text)
    vowels_count = count_vowels(text)
    is_palindrom = palindrom(text)

    print(f"Кількість голосних {vowels_count}")
    print(is_palindrom)
    return cleaned_text


user_text = input("Введіть текст: ")
result_text = analyze_text(user_text)
print(f"Текст без пунктуації: {result_text}")
