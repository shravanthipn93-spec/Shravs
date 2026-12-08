correct_user_id = "student"
correct_password = "python123"

user_id = ""
password = ""

while user_id != correct_user_id or password != correct_password:
    user_id = input("Enter user ID: ")
    password = input("Enter password: ")

    if user_id != correct_user_id or password != correct_password:
        print("Incorrect user ID or password. Try again.")

print("Login successful!")