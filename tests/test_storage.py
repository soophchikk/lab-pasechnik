import json
import pytest
from models import ExoticPet, Pet
from storage import SaveManager

@pytest.fixture
def save_path(tmp_path):
    return tmp_path / "pet_save.json"

@pytest.mark.parametrize("pet_class", [Pet, ExoticPet])
def test_save_and_load_pet(save_path, pet_class):
    manager = SaveManager(filename=save_path)
    pet = pet_class("Гоша", age=2, hunger=20.5, mood=72, energy=63)

    manager.save(pet)

    expected_data = {
        "name": "Гоша",
        "age": 2,
        "hunger": 20.5,
        "mood": 72,
        "energy": 63,
    }
    if pet_class is ExoticPet:
        expected_data["type"] = "exotic"

    assert json.loads(save_path.read_text(encoding="utf-8")) == expected_data
    assert manager.load() == expected_data

def test_load_old_save_from_lab5(save_path):
    legacy_path = save_path.with_name("pet_data.json")
    legacy_data = {"name": "Барсик", "age": 3, "hunger": 80, "mood": 50, "energy": 25}
    legacy_path.write_text(json.dumps(legacy_data), encoding="utf-8")
    manager = SaveManager(save_path)

    assert manager.load() == legacy_data
    assert not save_path.exists()

    manager.save(Pet("Гоша"))

    assert manager.load()["name"] == "Гоша"
    assert json.loads(legacy_path.read_text(encoding="utf-8")) == legacy_data

def test_load_earlier_save_without_age(save_path):
    save_path.write_text(
        '{"name": "Барсик", "hunger": 0, "mood": 100, "energy": 10}',
        encoding="utf-8",
    )

    assert SaveManager(save_path).load()["age"] == 1

def test_load_malformed_json(save_path):
    save_path.write_text('{"name":', encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        SaveManager(save_path).load()

@pytest.mark.parametrize(
    "data",
    [
        [],
        {"name": "Барсик"},
        {"type": "unknown", "name": "Барсик", "hunger": 30, "mood": 40, "energy": 50},
        {"name": "Барсик", "age": "3", "hunger": 30, "mood": 40, "energy": 50},
        {"name": "Барсик", "hunger": 101, "mood": 40, "energy": 50},
        {"name": "Барсик", "hunger": 30, "mood": 40, "energy": True},
    ],
)
def test_load_invalid_data(save_path, data):
    save_path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(ValueError):
        SaveManager(save_path).load()

def test_load_missing_save(save_path):
    with pytest.raises(FileNotFoundError):
        SaveManager(save_path).load()