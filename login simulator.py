saved_username = "Christar"
saved_password = "1234"

print("=== Login Page ===")

for i in range(3):  # user has 3 attempts
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == saved_username and password == saved_password:
        print("Login successful! Welcome", username)
        break
    else:
        print("Incorrect details. Try again.")

else:
    print("Too many attempts. Access denied.")  