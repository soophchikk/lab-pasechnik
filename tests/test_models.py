from random import Random
import pytest
from models import ExoticPet, Pet

def test_pet_str():
    pet = Pet("Барсик", hunger=25, mood=70, energy=80)
    assert str(pet) == "Барсик: голод 25, настроение 70, энергия 80"

def test_feed():
    pet = Pet("Барсик")
    pet.feed()
    assert pet.hunger == 30
    assert pet.energy == 55

def test_play():
    pet = Pet("Барсик")
    pet.play()
    assert pet.hunger == 60
    assert pet.mood == 70
    assert pet.energy == 35

def test_sleep():
    pet = Pet("Барсик")
    pet.sleep()
    assert pet.hunger == 60
    assert pet.energy == 80

def test_random_events():
    pet = Pet("Барсик", rng=Random(1))
    assert "отказывается от еды" in pet.feed()
    assert (pet.hunger, pet.mood, pet.energy) == (50, 50, 50)

    pet = Pet("Барсик", rng=Random(1))
    assert "новую игрушку" in pet.play()
    assert (pet.hunger, pet.mood, pet.energy) == (60, 80, 35)

    pet = Pet("Барсик", rng=Random(1))
    assert "капризничает" in pet.sleep()
    assert (pet.hunger, pet.mood, pet.energy) == (60, 40, 80)

def test_properties_limit_values():
    pet = Pet("Барсик", hunger=-10, mood=110, energy=-5)
    assert (pet.hunger, pet.mood, pet.energy) == (0, 100, 0)

    pet.hunger = 110
    pet.mood = -10
    pet.energy = 120
    assert (pet.hunger, pet.mood, pet.energy) == (100, 0, 100)

    with pytest.raises(ValueError):
        pet.hunger = "много"
    assert pet.hunger == 100

def test_actions_keep_characteristics_within_bounds():
    pet = Pet("Барсик", hunger=5, mood=95, energy=10)
    pet.feed()
    assert pet.hunger == 0

    pet.play()
    assert (pet.mood, pet.energy) == (100, 0)
    assert "слишком устал" in pet.play()

    pet = Pet("Рыжик", hunger=99, energy=95)
    pet.sleep()
    assert (pet.hunger, pet.energy) == (100, 100)

def test_rename_and_age():
    pet = Pet("Барсик", age=3)
    pet.name = " Рыжик "
    assert pet.name == "Рыжик"
    assert pet.age == 3

    with pytest.raises(ValueError):
        pet.name = " "
    assert pet.name == "Рыжик"

def test_exotic_pet_inherits_play():
    pet = ExoticPet("Геккон", age=2)
    assert isinstance(pet, Pet)
    assert pet.age == 2

    pet.play()
    assert (pet.hunger, pet.mood, pet.energy) == (60, 70, 35)

@pytest.mark.parametrize(
    "pet_class, food, hunger, energy",
    [
        (Pet, "обычная еда", 30, 55),
        (ExoticPet, "обычная еда", 50, 50),
        (Pet, "особая еда", 50, 50),
        (ExoticPet, "особая еда", 30, 55),
    ],
)
def test_feed_depends_on_pet_class(pet_class, food, hunger, energy):
    pet = pet_class("Питомец")
    pet.feed(food)
    assert pet.hunger == hunger
    assert pet.energy == energy

def test_status():
    pet = Pet("Барсик", age=2, hunger=80, mood=10, energy=20)
    assert pet.needs_attention() == [
        "Питомец очень голоден!",
        "Питомец грустит!",
        "Питомец сильно устал!",
    ]
    assert "Возраст: 2" in pet.status()
    assert "Голод: 80" in pet.status()
    pet.energy = 10
    assert "Питомец плохо себя чувствует!" in pet.status()

def test_available_actions():
    pet = Pet("Барсик", energy=10)
    assert pet.available_actions() == ["feed", "play", "sleep"]

    pet.energy = 9
    assert pet.available_actions() == ["feed", "sleep"]