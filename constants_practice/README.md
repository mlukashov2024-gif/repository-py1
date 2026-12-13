# Звіт до роботи
## Тема: Дослідження вбудованих констант у Python (відпрацювання 20.10.2026)
### Мета роботи: перевірити поведінку та типи вбудованих констант Python у консолі й Jupyter Notebook, закріпити вміння оформлювати звіт у окремій папці репозиторію.

---
### Виконання роботи
* Результати виконання завдання:
  1. У межах окремої папки `constants_practice` створено скрипт `constants_practice.py` та ноутбук `constants_practice.ipynb`.
  2. У програмі перевірено значення та типи шести констант глобального простору імен: `True`, `False`, `None`, `Ellipsis`, `NotImplemented` і `__debug__`.
  3. Проведено додаткові перевірки: числовий еквівалент булевих значень через `int()`, тотожність `Ellipsis is ...` та перевірку `None is None`.
* Вставлені рисунки запуску програми:
  ![Результат запуску constants_practice.py](./pictures/constants_run.png "Скріншот виконання constants_practice.py")
* Код програми (`constants_practice.py`):
  ```python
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
  ```
* Отриманий вивід у консолі:
  ```text
  === Дослідження вбудованих констант Python ===
  True            | значення: True             | тип: <class 'bool'>
  False           | значення: False            | тип: <class 'bool'>
  None            | значення: None             | тип: <class 'NoneType'>
  Ellipsis        | значення: Ellipsis         | тип: <class 'ellipsis'>
  NotImplemented  | значення: NotImplemented   | тип: <class 'NotImplementedType'>
  __debug__       | значення: True             | тип: <class 'bool'>

  === Додаткова перевірка властивостей ===
  True як int: 1 | False як int: 0
  Ellipsis == ... : True
  Перевірка None через is None: True
  ```

---
### Висновок:
- :question: Що зроблено в роботі: написано скрипт `constants_practice.py` і ноутбук `constants_practice.ipynb` у виділеній папці, досліджено базові системні константи Python.
- :question: Чи досягнуто мети роботи: так, перевірено значення та типи кожної константи, файли структуровано під окрему роботу.
- :question: Які нові знання отримано: закріплено різницю між `bool` і `int`, поведінку `NoneType`, призначення `Ellipsis`, `NotImplemented` і прапорця `__debug__`.
- :question: Чи вдалось відповісти на всі питання задані в ході роботи: так, усі типи й порівняння перевірено на практиці.
- :question: Чи вдалося виконати всі завдання: так, виконано і текстовий скрипт, і комірки в Jupyter Notebook.
- :question: Чи виникли складності у виконанні завдання: складнощів не виникло, синтаксис простий і зрозумілий.
- :question: Чи подобається такий формат здачі роботи (Feedback): так, фіксація результату в окремому каталозі GitHub зручна для перевірки.
- :question: Побажання для покращення (Suggestions): додавати короткий шаблон перевірки з прапорцем `-O` для демонстрації зміни `__debug__`.
