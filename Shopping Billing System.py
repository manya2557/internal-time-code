print("===== SHOPPING BILLING SYSTEM =====")

total = 0

while True:
    print("\n1. Add Item")
    print("2. Generate Bill")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        item = input("Enter item name: ")
        price = float(input("Enter item price: "))
        quantity = int(input("Enter quantity: "))

        if price > 0 and quantity > 0:
            amount = price * quantity
            total += amount

            print("Item:", item)
            print("Amount:", amount)
            print("Item added successfully!")
        else:
            print("Invalid price or quantity!")

    elif choice == 2:
        print("\n====== FINAL BILL ======")
        print("Total Amount: Rs.", total)

        if total >= 2000:
            discount = total * 0.10
            print("Discount: Rs.", discount)
            total -= discount

        print("Final Amount: Rs.", total)
        print("========================")

    elif choice == 3:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")