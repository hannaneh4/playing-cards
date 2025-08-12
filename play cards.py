import json
import random


def comparison(selected , player_cards , computer_cards ):
    if selected == 1:
         player = player_cards[0]["year"]
         computer = computer_cards[0]["year"]
    if selected == 2:
        player = player_cards[0]["horsepower"]
        computer = computer_cards[0]["horsepower"]
    if selected == 3:
        player = player_cards[0]["fuel_consumption"]
        computer = computer_cards[0]["fuel_consumption"]
    if selected == 4:
        player = player_cards[0]["price"]
        computer = computer_cards[0]["price"]
    if player == computer:
        print("Equal")
        return 0
    if player > computer:
        print("winner")
        return 1
    else:
        print("loser")
        return -1


cars = [
    {"brand": "Toyota", "model": "Corolla", "year": 2020, "horsepower": 132, "fuel_consumption": 6.5, "price": 20000},
    {"brand": "Toyota", "model": "Camry", "year": 2021, "horsepower": 203, "fuel_consumption": 7.8, "price": 25000},
    {"brand": "Honda", "model": "Civic", "year": 2019, "horsepower": 158, "fuel_consumption": 6.3, "price": 21000},
    {"brand": "Honda", "model": "Accord", "year": 2020, "horsepower": 192, "fuel_consumption": 7.5, "price": 24000},
    {"brand": "Ford", "model": "Focus", "year": 2018, "horsepower": 160, "fuel_consumption": 6.8, "price": 18000},
    {"brand": "Ford", "model": "Fusion", "year": 2019, "horsepower": 175, "fuel_consumption": 7.2, "price": 22000},
    {"brand": "BMW", "model": "X3", "year": 2021, "horsepower": 248, "fuel_consumption": 8.4, "price": 43000},
    {"brand": "BMW", "model": "X5", "year": 2022, "horsepower": 335, "fuel_consumption": 9.1, "price": 60000},
    {"brand": "Mercedes", "model": "C200", "year": 2020, "horsepower": 181, "fuel_consumption": 6.9, "price": 42000},
    {"brand": "Mercedes", "model": "E300", "year": 2021, "horsepower": 255, "fuel_consumption": 7.6, "price": 54000},
    {"brand": "Audi", "model": "A4", "year": 2019, "horsepower": 188, "fuel_consumption": 6.5, "price": 39000},
    {"brand": "Audi", "model": "Q5", "year": 2020, "horsepower": 248, "fuel_consumption": 7.9, "price": 43000},
    {"brand": "Kia", "model": "Sportage", "year": 2018, "horsepower": 181, "fuel_consumption": 8.1, "price": 26000},
    {"brand": "Kia", "model": "Optima", "year": 2019, "horsepower": 185, "fuel_consumption": 7.3, "price": 24000},
    {"brand": "Hyundai", "model": "Elantra", "year": 2020, "horsepower": 147, "fuel_consumption": 6.4, "price": 20000},
    {"brand": "Hyundai", "model": "Sonata", "year": 2021, "horsepower": 191, "fuel_consumption": 7.5, "price": 25000},
    {"brand": "Nissan", "model": "Altima", "year": 2019, "horsepower": 188, "fuel_consumption": 6.9, "price": 24000},
    {"brand": "Nissan", "model": "Maxima", "year": 2020, "horsepower": 300, "fuel_consumption": 9.0, "price": 35000},
    {"brand": "Peugeot", "model": "508", "year": 2018, "horsepower": 180, "fuel_consumption": 6.7, "price": 27000},
    {"brand": "Peugeot", "model": "3008", "year": 2019, "horsepower": 181, "fuel_consumption": 6.8, "price": 28000},
    {"brand": "Renault", "model": "Talisman", "year": 2018, "horsepower": 160, "fuel_consumption": 6.6, "price": 25000},
    {"brand": "Renault", "model": "Symbol", "year": 2019, "horsepower": 102, "fuel_consumption": 5.8, "price": 15000},
    {"brand": "Mazda", "model": "CX-5", "year": 2020, "horsepower": 187, "fuel_consumption": 7.4, "price": 29000},
    {"brand": "Mazda", "model": "Mazda3", "year": 2021, "horsepower": 186, "fuel_consumption": 6.5, "price": 25000}
]

with open("cars.json", "w", encoding="utf-8") as file:
    json.dump(cars, file, ensure_ascii=False, indent=4)

print("hello")
player_cards = random.sample(cars , 12)
computer_cards = [car for car in cars if car not in player_cards]

while True:
    print(player_cards[0])
    print("1. year \n2. horsepower \n3. fuel_consumption \n4. price")
    selected = int(input("Enter a number : "))
    score = comparison( selected , player_cards , computer_cards)
    if score == 1:
        card_c = computer_cards[0]
        computer_cards.pop(0)
        player_cards.append(card_c)
        card_p = player_cards[0]
        player_cards.pop(0)
        player_cards.append(card_p)
    if score == 0:
        card_c = computer_cards[0]
        computer_cards.pop(0)
        computer_cards.append(card_c)
        card_p = player_cards[0]
        player_cards.pop(0)
        player_cards.append(card_p)
    if score == -1:
        card_c = computer_cards[0]
        computer_cards.pop(0)
        computer_cards.append(card_c)
        card_p = player_cards[0]
        player_cards.pop(0)
        computer_cards.append(card_p)
    number = len(player_cards)
    print(f"number of cards : {number}")
    if len(player_cards) == 0 or len(player_cards) == 24 :
        break
print("finish")


