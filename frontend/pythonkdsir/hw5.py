d = {}

for i in range(3):

    un = input("Enter username: ")

    while True:
        pas = input("Enter password: ")

        if (len(pas) > 8 and
            any(x.isdigit() for x in pas) and
            any(x.islower() for x in pas) and
            any(x.isupper() for x in pas) and
            any(not x.isalnum() for x in pas)):

            pas2 = input("Enter password again: ")

            if pas == pas2:
                d[un] = pas
                print("Account created successfully")
                break
            else:
                print("Passwords do not match. Try again.")

        else:
            print("Password conditions not satisfied. Try again.")



for attempt in range(5):

    un = input("Enter username: ")
    pas = input("Enter password: ")

    if un in d and d[un] == pas:
        print("Login successful. Access allowed.")
        break
    else:
        print("Invalid username or password.")
        print("Attempts left:", 4 - attempt)

else:
    print("Maximum attempts reached. Access denied.")   