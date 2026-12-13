from pathlib import Path


class MyName:
    """Клас для представлення імені користувача та базової роботи з ООП."""

    total_names = 0  # Лічильник створених об'єктів класу

    def __init__(self, name=None) -> None:
        """Ініціалізація екземпляра з перевіркою символів і приведенням регістру."""
        if name is None:
            self.name = self.anonymous_user().name
        else:
            if not isinstance(name, str) or not name.isalpha():
                raise ValueError("Ім'я може містити лише літери!")
            self.name = name.capitalize()

        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає текстове представлення користувача."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає стандартну поштову адресу користувача."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає повний опис запису у форматі User #<id>: <name> (<email>)."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.lviv.ua") -> str:
        """Формує email із можливістю задати довільний домен після @."""
        return f"{self.name.lower()}@{domain}"

    def letters_count(self) -> int:
        """Підраховує кількість літер в імені за допомогою len()."""
        return len(self.name)

    @classmethod
    def anonymous_user(cls):
        """Створює об'єкт для анонімного користувача."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message: str = "Hello to everyone!") -> str:
        """Статичний метод виводу привітання."""
        return f"You say: {message}"

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає рядок із даними користувача у текстовий файл."""
        target = Path(__file__).resolve().parent / filename
        with target.open("a", encoding="utf-8") as handle:
            handle.write(self.full_name + "\n")


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    names = ("Bohdan", "Marta", "mykola", None)
    all_names = {raw_name: MyName(raw_name) for raw_name in names}

    # Очищаємо файл перед демонстраційним запуском
    users_file = Path(__file__).resolve().parent / "users.txt"
    if users_file.exists():
        users_file.unlink()

    for raw_name, person in all_names.items():
        print(f"{'>*<' * 15}")
        print(f"Об'єкт: {person}")
        print(f"Атрибут імені / ID: {person.name} / {person.my_id}")
        print(f"Кількість літер в імені: {person.letters_count()}")
        print(f"Властивість whoami: {person.whoami}")
        print(f"Властивість full_name: {person.full_name}")
        print(f"Альтернативна пошта: {person.create_email('student.lpnu.ua')}")
        print(f"Привітання: {person.say_hello('Вітаю з КН-31, працюємо з ООП!')}")
        print(
            f"total_names із класу: {MyName.total_names} / з об'єкта: {person.total_names}"
        )
        person.save_to_file()
        print(f"{'<*>' * 15}")

    print(
        f"Імен у кортежі: {len(names)}, створено екземплярів через __init__: {MyName.total_names}"
    )

    # Демонстрація перевірки некоректного імені
    try:
        MyName("Mykola123")
    except ValueError as err:
        print(f"Перехоплено очікувану помилку валідації: {err}")
