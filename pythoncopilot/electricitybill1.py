def calculate_bill(units: float) -> float:
    """Calculate an electricity bill using the sample rates below."""
    if units < 0:
        raise ValueError("Units consumed cannot be negative.")

    if units <= 100:
        return units * 1.5
    if units <= 200:
        return 100 * 1.5 + (units - 100) * 2.5
    if units <= 300:
        return 100 * 1.5 + 100 * 2.5 + (units - 200) * 4
    return 100 * 1.5 + 100 * 2.5 + 100 * 4 + (units - 300) * 6


def main() -> None:
    print("Sample electricity rates:")
    print("  First 100 units: 1.50 per unit")
    print("  Next 100 units:  2.50 per unit")
    print("  Next 100 units:  4.00 per unit")
    print("  Above 300 units: 6.00 per unit")

    try:
        units = float(input("Enter electricity consumed in units: "))
        bill = calculate_bill(units)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    print(f"Estimated electricity bill: {bill:.2f}")


if __name__ == "__main__":
    main()