# Практичне завдання: вбудовані константи мови Python
# Студент: Лукашов Микола, група КН-31

constants_list = [
    ("True", True),
    ("False", False),
    ("None", None),
    ("Ellipsis", Ellipsis),
    ("NotImplemented", NotImplemented),
    ("__debug__", __debug__),
]

print("=== Дослідження вбудованих констант Python ===")
for title, value in constants_list:
    print(f"{title:<15} | значення: {repr(value):<16} | тип: {type(value)}")

print("\n=== Додаткова перевірка властивостей ===")
print("True як int:", int(True), "| False як int:", int(False))
print("Ellipsis == ... :", Ellipsis is ...)
print("Перевірка None через is None:", None is None)
