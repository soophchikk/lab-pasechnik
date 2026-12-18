import json
from pathlib import Path
from tempfile import TemporaryDirectory

from models import ExoticPet


class SaveManager:
    def __init__(self, filename=None):
        if filename is None:
            filename = Path(__file__).with_name("pet_save.json")
        self._path = Path(filename)

    def save(self, pet):
        data = {
            "name": pet.name,
            "age": pet.age,
            "hunger": pet.hunger,
            "mood": pet.mood,
            "energy": pet.energy,
        }
        if isinstance(pet, ExoticPet):
            data["type"] = "exotic"

        # Основное сохранение заменяется только после записи нового файла.
        with TemporaryDirectory(dir=self._path.parent) as folder:
            temp_path = Path(folder) / self._path.name
            with temp_path.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
                file.write("\n")
            temp_path.replace(self._path)

    def load(self):
        path = self._path
        if path.name == "pet_save.json" and not path.exists():
            path = path.with_name("pet_data.json")
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("В сохранении должен быть JSON-объект.")
        if data.get("type", "pet") not in ("pet", "exotic"):
            raise ValueError("Неизвестный тип питомца в сохранении.")
        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("В сохранении должна быть непустая кличка.")
        age = data.setdefault("age", 1)
        if type(age) is not int or age < 0:
            raise ValueError("Возраст должен быть целым неотрицательным числом.")
        for key in ("hunger", "mood", "energy"):
            value = data.get(key)
            if type(value) not in (int, float) or not 0 <= value <= 100:
                raise ValueError(f"В поле {key} нужно число от 0 до 100.")
        return data