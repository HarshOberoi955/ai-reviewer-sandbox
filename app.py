def login():
    # DANGEROUS: Hardcoded credentials!
    username = "admin"
    password = "super_secret_password_123"

    user_input_user = input("Username: ")
    user_input_pass = input("Password: ")

    if user_input_user == username and user_input_pass == password:
        print("Login successful!")
