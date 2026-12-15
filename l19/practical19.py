# 1 Напишіть функцію, яка формує короткий опис товару
# для інтернет-магазину.
# Параметри:
# ● str – назва товару
# ● float – ціна товару
# ● str – валюта, за замовчуванням грн
# ● bool – чи є в наявності, за замовчуванням True


def describe_product(name: str, price: float, currency="грн", available=True):
    print(f"Товар: {name}")
    print(f"Ціна: {price} {currency}")

    if available:
        print("Наявність: є в наявності")
    else:
        print("Наявність: немає в наявності")


describe_product("Ноутбук", 25_000)
describe_product("Ноутбук", 25_000, currency="грн", available=True)
describe_product("Ноутбук", 25_000, "грн", "є в наявності")

describe_product("Лампа", 21.50, currency="usd", available=False)
describe_product("Лампа", 21.50, "usd", False)
