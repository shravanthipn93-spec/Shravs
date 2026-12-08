number = int(input("Enter an integer: "))
remaining = abs(number)
largest_digit = 0

while remaining > 0:
    digit = remaining % 10
    if digit > largest_digit:
        largest_digit = digit
    remaining //= 10

print("Largest digit:", largest_digit)