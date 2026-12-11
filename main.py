import random
random.seed(42)

import storage

from pet_data import *

print("===Тамагочи===")
name = input("Введите имя питомца:")
age = start_age
hunger =  start_hunger
mood = start_mood
energy = start_energy

print("Питомец", name, "появился!")

while True:
    command = input("Введите команду (feed, play, sleep, status, rename, exit): ")
    if command == "feed":
        add_actions(used_actions, "feed")
        event = random.randint(1, 3)
        if event == 1:
            print(name, "отказыввется от еды!")
        else:
            hunger = feed(hunger)
            energy = clamp(energy + 5, 0, 100)
            print(name, "покушал!")

    elif command == "play":
        add_actions(used_actions, "play")
        mood = play(mood)
        energy = clamp(energy - 15, 0, 100)
        hunger = clamp(hunger + 10, 0, 100)
        event = random.randint(1, 3)
        if event == 1:
            mood = clamp(mood + 10, 0, 100)
            print(name, "нашел новую игрушку и стал счастливее!")
        else:
            print("Вы поиграли с", name)

    elif command == "sleep":
        add_actions(used_actions, "sleep")
        energy = sleep(energy)
        hunger = clamp(hunger + 10, 0, 100)
        event = random.randint(1, 3)
        if event == 1:
            mood = clamp(mood - 10, 0, 100)
            print(name, "капризничает и не хочет спать!")
        else:
            print(name, "поспал!")

    elif command == "status":
        print("Имя:", name)
        print("Возраст:", age)
        print("Голод:", hunger)
        print("Настроение:", mood)
        print("Энергия:", energy)

        if mood <= 10 and energy <= 10 and hunger >= 80:
            print("Питомец плохо себя чувствует!")
        else:
            if hunger >= 80:
                print("Питомец очень голоден!")
            if mood <= 10:
                print("Питомец грустит!")
            if energy <= 20:
                print("Питомец сильно устал!")
            if hunger < 70 and mood > 10 and energy > 10:
                print("Питомец хорошо себя чувствует!")


    elif command == "rename":
        new_name = input("Введите новое имя: ")

        if new_name != "":
            name = new_name
            print("Теперь питомца зовут", name)
        else:
            print("Имя не может быть пустым!")

    elif command == "help":
        show_help()

    elif command == "save":
        storage.save_pet("pet_data.json", name, age, hunger, mood, energy)
        print("Данные питомца сохранены!")

    elif command == "load":
        try:
            data = storage.load_pet("pet_data.json")
            name = data["name"]
            age = data["age"]
            hunger = data["hunger"]
            mood = data["mood"]
            energy = data["energy"]
            print("Данные питомца загружены!")
        except FileNotFoundError:
            print("Файл с данными питомца не найден!")
        except ValueError as error:
            print("Ошибка при загрузке данных питомца:", error)

    elif command == "exit":
        print("Игра завершена!")
        break

    else:
        print("Неизвестная команда!")