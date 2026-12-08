numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]

if numbers:
    print("Largest number:", max(numbers))
else:
    print("Please enter at least one number.")