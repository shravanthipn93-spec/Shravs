marks = int(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Marks must be between 0 and 100.")
else:
    match marks:
        case _ if marks >= 91:
            grade = "A1"
        case _ if marks >= 81:
            grade = "A2"
        case _ if marks >= 71:
            grade = "B1"
        case _ if marks >= 61:
            grade = "B2"
        case _ if marks >= 51:
            grade = "C1"
        case _ if marks >= 41:
            grade = "C2"
        case _ if marks >= 33:
            grade = "D"
        case _:
            grade = "E (needs improvement)"

    print(f"Grade: {grade}")