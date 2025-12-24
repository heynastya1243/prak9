count = 0
found_alexandra = False

name = input("Введите имя участника (или 'стоп' для завершения ввода): ")
while name != 'стоп':
    if name == 'Александра':
        found_alexandra = True
    elif found_alexandra and name != 'Левон':
        count += 1
    elif name == 'Левон':
        break
    name = input("Введите имя участника (или 'стоп' для завершения ввода): ")

print(count)
