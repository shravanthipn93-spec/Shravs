numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]

if not numbers:
    print("Please enter at least one number.")
else:
    print("Largest number:", max(numbers))