import pytest
import pet_data

@pytest.mark.parametrize(
    "hunger, mood, energy, expected",
    [
        (10, 80, 90, ["hunger"]),
        (80, 20, 90, ["mood"]),
        (80, 80, 10, ["energy"]),
        (80, 80, 80, []),
        (10, 20, 15, ["hunger", "mood", "energy"]),
        (-5, 80, 90, [])
    ]
)
def test_attention_list(hunger, mood, energy, expected):
    result = pet_data.attention_list(hunger, mood, energy)

    assert result == expected

@pytest.mark.parametrize(
    "energy, expected",
    [
        (80, ["feed", "play"]),
        (30, ["feed", "play"]),
        (20, ["feed", "play", "sleep"]),
        (0, ["feed", "play", "sleep"])
    ]
)
def test_available_actions(energy, expected):
    result = pet_data.available_actions(energy)
    assert result == expected

def test_status_messages():
    result = pet_data.status_messages("Крип", 3, 70, 80, 45)
    assert result == ["Имя: Крип", "Возраст: 3", "Сытость: 70", "Настроение: 80", "Энергия: 45"]
