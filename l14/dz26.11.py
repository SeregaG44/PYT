# 1 Ви з другом йдете до магазину за покупками. Кожен із вас має
# власний список товарів, які потрібно придбати. Деякі товари можуть
# повторюватися в обох списках.
# Посилання на списки товарів. На їх основі створіть нові списки:
# ● Усі товари з обох списків (об'єднайте списки).
# ● Усі товари з обох списків, але без повторень.
# ● Товари, які є в обох списках.
# ● Товари, які є у вашому списку, але відсутні у списку друга.


my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

old_list = []
old_list_p = []
general_list = []
my_list_p = []

old_list = my_list + friend_list  # 1
print(f"Загальний: {old_list}")  # 1.1

for i in my_list:  # 3
    if i in friend_list:
        general_list.append(i)

for i in my_list:
    if i in friend_list:
        my_list.remove(i)
        my_list_p = my_list

for i in my_list[:]:  # 2
    if i in friend_list:
        my_list.remove(i)
        friend_list.remove(i)
        old_list_p = my_list + friend_list
print(f"Без повторень: {old_list_p}")  # 2.2

print(f"В обох списках: {general_list}")  # 3.3
print(f"Мій без повторів: {my_list_p}")  # 4.4
