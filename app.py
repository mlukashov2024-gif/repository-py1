"""
Лабораторна робота: Основи програмування на Python
Студент: Лукашов Микола (КН-31)
"""

from random import randint

# 1. Ознайомлення з основними типами даних
user_name = "Микола Лукашов"
group_code = "КН-31"
semester = 3
rating = 4.75
tech_stack = ["Python", 3.12, True, "ООП"]
profile = {"name": user_name, "group": group_code, "semester": semester}
geo_point = (49.8397, 24.0297)
unique_tags = {"kn31", "python_basics", "lviv"}

print(f"Студент: {user_name}, Група: {group_code}, Семестр: {semester}, Рейтинг: {rating}")
print(f"Список: {tech_stack}")
print(f"Словник: {profile}")
print(f"Кортеж: {geo_point}")
print(f"Множина: {unique_tags}")

# 2. Вбудовані константи
print("Константа True:", True)
print(f"Константа False: {False}")
print(f"Константа None: {None}, тип: {type(None)}")
print(f"Константа Ellipsis: {...}, тип: {type(...)}")

# 3. Вбудовані функції
print(abs(-25.4), f"дорівнює {abs(25.4)}, перевірка рівності:", abs(-25.4) == abs(25.4))
print(f"Кількість елементів у списку: {len(tech_stack)}")
print(f"Тип змінної rating: {type(rating)}")

# 4. Цикли for та while з else
modules = ["Змінні", "Типи даних", "Функції", "Класи"]
for idx in range(len(modules)):
    print(f"Тема {idx + 1}: {modules[idx]}")
else:
    print("Цикл for завершився без break")

counter = 0
while counter < 3:
    print(f"Ітерація while: {counter}")
    counter += 1
else:
    print("Цикл while успішно завершився")

# 5. Розгалуження
status_flag = randint(0, 1)
print(f"Прапорець активний ({status_flag})" if status_flag else f"Прапорець неактивний ({status_flag})")

# 6. Обробка винятків try -> except -> finally
divisor = 0
try:
    print("Ділення числа на нуль:")
    result = 100 / divisor
except ZeroDivisionError as err:
    print("Перехоплено помилку:", err)
finally:
    print("Блок finally виконався")

# 7. Контекстний менеджер with для роботи з файлами
try:
    with open("README.md", "r", encoding="utf-8") as file:
        print("Перші рядки файлу README.md:")
        for line_no, line in enumerate(file):
            if line_no < 5:
                print(f"  {line_no + 1}: {line.strip()}")
except FileNotFoundError:
    print("Файл README.md не знайдено.")

# 8. Лямбда-функції
def make_student(name, age):
    return name, age

calc_info = lambda name, age: f"Студент: {name}, вік: {age}"
print("Звичайна функція:", make_student)
print("Лямбда-функція:", calc_info)
print("Прямий виклик лямбди:", calc_info("Микола", 18))
print("Виклик із розпакуванням:", calc_info(*make_student("Микола", 18)))
