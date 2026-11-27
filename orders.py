def calculate_total(items_total, delivery_price):
    return items_total + delivery_price


print(f"order=420 total={calculate_total(2300, 0)} RUB")
print(f"order=42 total={calculate_total(2000, 300)} RUB")
