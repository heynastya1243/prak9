price = int(input("Введите стоимость услуги ведьмака (натуральное число): "))
coins_count = 0

while price >= 25:
    price -= 25
    coins_count += 1

while price >= 10:
    price -= 10
    coins_count += 1

while price >= 5:
    price -= 5
    coins_count += 1

while price >= 1:
    price -= 1
    coins_count += 1

print(coins_count)
