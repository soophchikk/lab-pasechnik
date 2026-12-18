from random import Random
from models import ExoticPet, Pet
from storage import SaveManager

class PetGame:
    def __init__(self, storage=None):
        if storage is None:
            storage = SaveManager()
        self._storage = storage
        self._pet = None
        self._rng = Random(42)

    def run(self):
        print("===Тамагочи===")
        self._show_help()
        try:
            while True:
                command = input("\nВведите команду: ").strip().lower()

                if command == "exit":
                    break
                elif command == "help":
                    self._show_help()
                elif command == "new":
                    self._new_pet()
                elif command == "load":
                    self._load()
                elif command not in ("status", "feed", "play", "sleep", "rename", "save"):
                    print("Неизвестная команда. Введите help, чтобы увидеть меню.")
                elif self._pet is None:
                    print("Создайте питомца командой new или загрузите его командой load.")
                elif command == "status":
                    print(self._pet.status())
                    print("Доступные действия:", ", ".join(self._pet.available_actions()))
                elif command == "feed":
                    self._feed()
                elif command == "play":
                    print(self._pet.play())
                elif command == "sleep":
                    print(self._pet.sleep())
                elif command == "rename":
                    self._rename()
                elif command == "save":
                    self._save()
        except (EOFError, KeyboardInterrupt):
            print()
        print("Игра завершена.")

    def _show_help(self):
        print("new — создать питомца")
        print("status — показать характеристики и доступные действия")
        print("feed — покормить")
        print("play — поиграть")
        print("sleep — уложить спать")
        print("rename — переименовать")
        print("save — сохранить, load — загрузить")
        print("help — показать меню, exit — выйти")

    def _new_pet(self):
        choice = input("Тип питомца (1 — обычный, 2 — экзотический): ").strip()
        if choice == "1":
            pet_class = Pet
        elif choice == "2":
            pet_class = ExoticPet
        else:
            print("Некорректный выбор. Введите new и выберите 1 или 2.")
            return

        name = input("Кличка питомца: ")
        try:
            self._pet = pet_class(name, rng=self._rng)
            print(f"Питомец {self._pet.name} появился!")
        except ValueError as error:
            print(error)

    def _feed(self):
        food = "обычная еда"
        if self._pet.food != food:
            food = input("Введите еду (обычная еда / особая еда): ").strip().lower()
        print(self._pet.feed(food))

    def _rename(self):
        name = input("Введите новое имя: ")
        try:
            self._pet.name = name
            print(f"Теперь питомца зовут {self._pet.name}.")
        except ValueError as error:
            print(error)

    def _save(self):
        try:
            self._storage.save(self._pet)
            print("Игра сохранена.")
        except OSError as error:
            print(f"Не удалось сохранить игру: {error}")

    def _load(self):
        try:
            data = self._storage.load()
            if data.get("type") == "exotic":
                pet_class = ExoticPet
            else:
                pet_class = Pet

            self._pet = pet_class(
                data["name"],
                data["age"],
                data["hunger"],
                data["mood"],
                data["energy"],
                rng=self._rng,
            )
            print("Игра загружена.")
            print(self._pet)
        except FileNotFoundError:
            print("Файл сохранения не найден.")
        except (OSError, ValueError) as error:
            print(f"Не удалось загрузить игру: {error}")