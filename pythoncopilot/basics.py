try:
    number = int(input("Enter a whole number: "))
except ValueError:
    print("Please enter a valid whole number.")
else:
    if number % 2 == 0:
        print(f"{number} is divisible by 2.")
    else:
        print(f"{number} is not divisible by 2.")


