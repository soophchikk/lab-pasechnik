class Pet:
    def __init__(self, name, age=1, hunger=50, mood=50, energy=50):
        self._name = name
        self._age = age
        self._hunger = hunger
        self._mood = mood
        self._energy = energy

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Имя не может быть пустым")
        self._name = value

    @property
    def age(self):
        return self._age

    @property
    def hunger(self):
        return self._hunger

    @hunger.setter
    def hunger(self, value):
        self._hunger = max(0, min(100, value))

    @property
    def mood(self):
        return self._mood

    @mood.setter
    def mood(self, value):
        self._mood = max(0, min(100, value))

    @property
    def energy(self):
        return self._energy

    @energy.setter
    def energy(self, value):
        self._energy = max(0, min(100, value))

    def feed(self, food="обычная еда"):
        self.hunger += 20
        return f"{self.name} покушал(а)."

    def play(self):
        self.mood += 20
        self.energy -= 10
        return f"{self.name} поиграл(а)."

    def sleep(self):
        self.energy += 30
        self.hunger -= 10
        return f"{self.name} поспал(а)."

    def status(self):
        messages = [
            f"Имя: {self.name}",
            f"Возраст: {self.age}",
            f"Сытость: {self.hunger}",
            f"Настроение: {self.mood}",
            f"Энергия: {self.energy}"
        ]

        attention = [
            message
            for message, condition in [
                ("Питомец голоден!", self.hunger <= 20),
                ("Питомец грустит!", self.mood <= 10),
                ("Питомец устал!", self.energy <= 10)
            ]
            if condition
        ]

        messages.extend(attention)

        return "\n".join(messages)

    def available_actions(self):
        actions = ["feed", "play", "sleep"]

        available = [
            action
            for action in actions
            if action != "play" or self.energy >= 10
        ]

        return available

    def __str__(self):
        return (
            f"{self.name}: сытость {self.hunger}, "
            f"настроение {self.mood}, энергия {self.energy}"
        )


class ExoticPet(Pet):
    def feed(self, food="обычная еда"):
        if food != "особая еда":
            return f"{self.name} отказывается от такой еды!"

        self.hunger += 20
        return f"{self.name} покушал(а) особую еду!"
