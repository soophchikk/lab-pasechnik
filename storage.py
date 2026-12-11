
import json

def save_pet(filename, name, age, hunger, mood, energy):
    data = {
        "name": name,
        "age": age,
        "hunger": hunger,
        "mood": mood,
        "energy": energy
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def load_pet(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError("Неверный формат файла")
    if not isinstance(data["name"], str):
        raise ValueError("Имя должно быть строкой")
    if type(data["age"]) != int:
        raise ValueError("Возраст должен быть числом")
    if type(data["hunger"]) not in (int, float):
        raise ValueError("Сытость должна быть числом")
    if type(data["mood"]) not in (int, float):
        raise ValueError("Настроение должно быть числом")
    if type(data["energy"]) not in (int, float):
        raise ValueError("Энергия должна быть числом")
    return data
