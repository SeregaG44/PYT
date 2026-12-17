# 1 Напишіть функцію, яка формує короткий опис товару
# для інтернет-магазину.
# Параметри:
# ● str – назва товару
# ● float – ціна товару
# ● str – валюта, за замовчуванням грн
# ● bool – чи є в наявності, за замовчуванням True


# def describe_product(name: str, price: float, currency="грн", available=True):
#    print(f"Товар: {name}")
#    print(f"Ціна: {price} {currency}")

#    if available:
#        print("Наявність: є в наявності")
#    else:
#        print("Наявність: немає в наявності")


# describe_product("Ноутбук", 25_000)
# describe_product("Ноутбук", 25_000, currency="грн", available=True)
# describe_product("Ноутбук", 25_000, "грн", "є в наявності")

# describe_product("Лампа", 21.50, currency="usd", available=False)
# describe_product("Лампа", 21.50, "usd", False)


# 2 Напишіть функцію для оформлення замовлення в кав'ярні.
# Параметри:
# ● str – назва напою
# ● str – розмір, один з малий, середній великий
# ● str – вид молока(звичайне, вівсяне, мигдальне) або без молока,
# за замовчуванням без молока
# ● int – кількість ложок цукру, якщо 0 то пишіть без цукру,
# інакше {num} ложок цукру
# ● bool – з собою чи в закладі, за замовчуванням False


def print_order(name: str, size: str, milk: str, sugar: int, to_go=False):
    if not name:
        name = input("Назва напою: ").strip().lower()
    print(f"Назва напою: {name}")

    size = input("Який розмір (малий, середній, великий): ").lower().strip()
    if size == "малий":
        print(f"Розмір,: {size}")
    elif size == "середній":
        print(f"Розмір,: {size}")
    elif size == "великий":
        print(f"Розмір,: {size}")
    else:
        print("Такого розміру в нас не має")

    milk = input("Вид молока (звичайне, вівсяне, мигдальне): ")
    if milk == "звичайне":
        print(f"{milk} молоко")
    elif milk == "вівсяне":
        print(f"{milk} молоко")
    elif milk == "мигдальне":
        print(f"{milk} молоко")
    else:
        print("Без молока")

    sugar = int(input("Кількість ложок цукру: "))
    if sugar == 0:
        print("без цукру")

    else:
        print(f"{sugar} ложок цукру")

    if to_go:
        print("В закладі")

    else:
        print("З собою")


print_order("", "", "", 0, to_go=True)
