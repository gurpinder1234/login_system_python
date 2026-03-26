users = {}

while True:
    choice = input("Do you want to login or signup? (or type exit): ")

    if choice == "login":
        usr = input("Write username: ")
        pas = input("Write password: ")

        if usr in users and users[usr] == pas:
            print("Logged in successfully")
        else:
            print("Wrong username or password")

    elif choice == "signup":
        print("Signup:")

        usr = input("Create username: ")
        pas = input("Create password: ")

        users[usr] = pas
        print("Signup done successfully. Now login.")

    elif choice == "exit":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
    

    