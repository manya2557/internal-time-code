balance = 10000

while True:

    print("\n===== MINI ATM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print("Your balance is:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Amount deposited successfully!")
        print("Updated balance:", balance)

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))

        if amount <= balance and amount > 0:
            balance -= amount
            print("Please collect your money.")
            print("Remaining balance:", balance)

        else:
            print("Insufficient balance or invalid amount!")

    elif choice == 4:
        print("Thank you for using Mini ATM!")
        break

    else:
        print("Invalid choice! Try again.")