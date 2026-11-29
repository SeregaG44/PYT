# 1 Ви з другом йдете до магазину за покупками. Кожен із вас має
# власний список товарів, які потрібно придбати. Деякі товари можуть
# повторюватися в обох списках.
# Посилання на списки товарів. На їх основі створіть нові списки:
# ● Усі товари з обох списків (об'єднайте списки).
# ● Усі товари з обох списків, але без повторень.
# ● Товари, які є в обох списках.
# ● Товари, які є у вашому списку, але відсутні у списку друга.


# my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
# friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

# old_list = []    #Усі товари з обох списків (об'єднайте списки).
# old_list_p = []  #Усі товари з обох списків, але без повторень.
# general_list = [] #Товари, які є в обох списках.
# my_list_p = []    #Товари, які є у вашому списку, але відсутні у списку друга.

# old_list = my_list + friend_list  # 1
# print(f"Загальний: {old_list}")  # 1.1

# for item in my_list:  # 3
#    if item in friend_list:
#        general_list.append(item)

# for item in my_list:
#    if item in friend_list:
#        my_list.remove(item)
#        my_list_p = my_list

# for i in my_list[:]:  # 2
#    if i in friend_list:
#        my_list.remove(i)
#        friend_list.remove(i)
#        old_list_p = my_list + friend_list
# print(f"Без повторень: {old_list_p}")  # 2.2

# print(f"В обох списках: {general_list}")  # 3.3
# print(f"Мій без повторів: {my_list_p}")  # 4.4
my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

# 1. Об'єднання списків
all_products = my_list + friend_list

# 2. Усі товари без повторень
unique_products = []

for product in all_products:
    if product not in unique_products:
        unique_products.append(product)

# 3. Товари, які є в обох списках
common_products = []

for product in my_list:
    if product in friend_list:
        common_products.append(product)

# 4. Товари, які є тільки у моєму списку
my_unique_products = []

for product in my_list:
    if product not in friend_list:
        my_unique_products.append(product)

print(f"Усі товари: {all_products}")
print(f"Без повторень: {unique_products}")
print(f"В обох списках: {common_products}")
print(f"Тільки в моєму списку: {my_unique_products}")
