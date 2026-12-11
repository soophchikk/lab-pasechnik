import pytest
import storage

@pytest.mark.parametrize(
    "name, age, hunger, mood, energy",
    [
        ("Крип", 3, 70, 80, 45),
        ("Боб", 5, 50, 60, 30),
        ("Луна", 2, 90, 40, 20)
    ]
)
def test_save_and_load_pet(tmp_path, name, age, hunger, mood, energy):
    filename = tmp_path / "pet_data.json"
    storage.save_pet(filename, name, age, hunger, mood, energy)
    loaded_data = storage.load_pet(filename)

    assert loaded_data["name"] == name
    assert loaded_data["age"] == age
    assert loaded_data["hunger"] == hunger
    assert loaded_data["mood"] == mood
    assert loaded_data["energy"] == energy

def test_load_pet_invalid_format(tmp_path):
    filename = tmp_path / "pet_save.json"
    filename.write_text(
        '{"name": 123, "age": 1, "hunger": 50, '
        '"mood": 50, "energy": 50}',
        encoding="utf-8")

    with pytest.raises(ValueError):
        storage.load_pet(filename)
