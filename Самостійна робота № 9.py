def calculate_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Ціна не може бути від'ємною")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Відсоток знижки має бути в межах від 0 до 100")
    return price * (100 - discount_percent) / 100


assert calculate_discount(200.0, 15.0) == 170.0
assert calculate_discount(100.0, 0.0) == 100.0
assert calculate_discount(100.0, 100.0) == 0.0
assert calculate_discount(0.0, 50.0) == 0.0
assert calculate_discount(80.0, 25.0) == 60.0

invalid_arguments = [(-1.0, 10.0), (100.0, -5.0), (100.0, 101.0), (-50.0, 200.0)]
for invalid_price, invalid_percent in invalid_arguments:
    try:
        calculate_discount(invalid_price, invalid_percent)
    except ValueError:
        pass
    else:
        raise AssertionError(f"ValueError не згенеровано для {invalid_price}, {invalid_percent}")

print(f"{calculate_discount(200.0, 15.0)} (автотести пройшли успішно)")


