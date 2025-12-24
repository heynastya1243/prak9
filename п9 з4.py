number = input("Введите натуральное число: ")
digit_3_count = 0
last_digit_count = 0
even_digits_count = 0
sum_greater_than_5 = 0
product_greater_than_7 = 1
zero_and_five_count = 0
last_digit = number[-1]

i = 0
while i < len(number):
    digit = int(number[i])

    if digit == 3:
        digit_3_count += 1

    if digit == int(last_digit):
        last_digit_count += 1

    if digit % 2 == 0:
        even_digits_count += 1

    if digit > 5:
        sum_greater_than_5 += digit

    if digit > 7:
        product_greater_than_7 *= digit

    # подсчёт 0 и 5
    if digit == 0 or digit == 5:
        zero_and_five_count += 1

    i += 1

if product_greater_than_7 == 1 and all(int(d) <= 7 for d in number):
    product_greater_than_7 = 1

print(digit_3_count)
print(last_digit_count)
print(even_digits_count)
print(sum_greater_than_5)
print(product_greater_than_7)
print(zero_and_five_count)
