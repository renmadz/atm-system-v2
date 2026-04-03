# ATM Project Version 3

accounts = {}

while True:
    print("\n=== Bank Interface ===")
    print("[1] Register.")
    print("[2] Login.")
    print("[3] Exit.")
    print()

    option = int(input("Select an option: "))

    if option == 1:
        print("\n=== Register a user ===")
        username = input("Register a username: ")
        if username in accounts:
            print("Username unavailable.")
        else:
            pin = int(input("Register a PIN: "))
            accounts[username] = {"pin": pin, "balance": 0, "history": []}
            print("User successfully registered!")

    elif option == 2:
        attempt_counter = 0
        while (attempt_counter < 3):
            logged_in = False
            print("\n=== Enter credentials ===")
            username = input("Username: ")
            pin = int(input("PIN: "))

            if username in accounts and accounts[username]["pin"] == pin:
                print("\nWelcome valued customer!")
                current_user = accounts[username]
                logged_in = True
                while (logged_in == True):
                    print("\n=== ATM Menu ===")
                    print("[1] Deposit.")
                    print("[2] Withdraw.")
                    print("[3] Check Balance.")
                    print("[4] Transaction History.")
                    print("[5] Exit.")
                    print()

                    selection = int(input("Select an option: "))

                    if selection == 1:
                        print("\n=== Deposit. ===")
                        amount = float(input("Enter amount to be deposited: "))
                        if amount < 0:
                            print("Please enter a positive amount.")
                        else:
                            current_user["balance"] += amount
                            current_user["history"].append(f"Deposited: +₱{amount:.2f}")
                            print(f"₱{amount:.2f} successfully deposited.")
                    elif selection == 2:
                        print("\n=== Withdraw. ===")
                        amount = float(input("Enter amount to be withdrawn: "))
                        if amount > current_user["balance"]:
                            print("Insufficient balance.")
                        else:
                            current_user["balance"] -= amount
                            current_user["history"].append(f"Withdrew: -₱{amount:.2f}")
                            print(f"₱{amount:.2f} successfully withdrawn.")
                    elif selection == 3:
                        print("=== Check Balance. ===")
                        print(f"Current balance:, ₱{current_user["balance"]}")
                    elif selection == 4:
                        print("\n=== Transaction History. ===")
                        if len(current_user["history"]) == 0:
                            print("Transaction history empty.")
                        else:
                            for transaction in current_user["history"]:
                                print(transaction)
                    elif selection == 5:
                        print("\nExiting...")
                        break
                    else:
                        print("\nInvalid input. Please select from the given options (1-5).")
                break
            else:
                print("Credentials are incorrect. Please try again.")
                attempt_counter += 1

    elif option == 3:
        print("\nExiting...")
        break
    else:
        print("\nInvalid input. Please select from the options (1-3).")

# Notes:
# Code written with some help from AI (ChatGPT).
# AI reminded me of dicitonaries and helped me get up to speed.
# Learned "flags" though still not proficient. Need further practice.
# AI helped with flags, exiting multiple loops at once, adding transaction history to dictionary, and locking each balance to a specific user.
# - \n -
# When prompted to select an option if enter is pressed without anything it throws an error. invalid literal for int() with base 10: ''.
# Still don't know the solution for the problem above.
# Utilized dictionaries.
# Still getting used to dictionaries and with this project I got familiarized with them further. Still need a lot of practice.
# Had trouble with exiting the ATM Menu. When [5] Exit. is chosen the program would prompt the user to login again instead of exiting to the Bank Interface loop.