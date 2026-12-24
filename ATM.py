balance = 10000
pin = 1234

entered_pin = int(input("Enter your ATM PIN: "))

if entered_pin == pin:

    while True:
        print("\n===== ATM MACHINE =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your balance is:", balance)

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Money deposited successfully!")

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= balance:
                balance -= amount
                print("Please collect your money!")
            else:
                print("Insufficient balance or invalid amount!")

        elif choice == 4:
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice!")

else:
    print("Incorrect PIN!")