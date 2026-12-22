# 1 Напишіть власний модуль string_utils.py з наступними функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається однаково задом наперед)
# Додатково у файлі string_utils.py напишіть код перевірки роботи функцій:
# користувач вводить назву функції та рядок, потрібно вивести результат.
# Ця перевірка не повинна запускатись при імпорті в іншому файл


def remove_punctuation(text: str) -> str:
    punctuation = ",.?!;:"
    result = ""
    for char in text:
        if char not in punctuation:
            result += char

    return result


text = ""
print(remove_punctuation(text))


def count_vowels(text: str) -> int:
    vowels = "аеєиіїоуюя"
    count = 0

    for ch in text:
        if ch in vowels:
            count += 1

    return count


def palindrom(text: str) -> bool:
    cleaned = text.replace(" ", "")
    if cleaned == cleaned[::-1]:
        return True
    else:
        return False


if __name__ == "__main__":
    text = "Привіт, світе! Як справи? Так: усе добре; дякую."
    print(remove_punctuation(text))

    print(count_vowels(text))

    text = "шалаш"
    print(palindrom(text))
