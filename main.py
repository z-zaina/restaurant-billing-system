menu = {
    "burger": 5,
    "pizza": 8,
    "fries": 3,
    "drink": 2
}

total = 0

while True:
    print("RESTAURANT MENU")
    print("Burger - $5")
    print("Pizza  - $8")
    print("Fries  - $3")
    print("Drink  - $2")
    print("5 - Checkout")

    choice = input("Select item: ").lower()

    if choice == "burger":
        total += menu["burger"]
        print("Burger added!")

    elif choice == "pizza":
        total += menu["pizza"]
        print("Pizza added!")

    elif choice == "fries":
        total += menu["fries"]
        print("Fries added!")

    elif choice == "drink":
        total += menu["drink"]
        print("Drink added!")

    elif choice == "5":
        print("\nCHECKOUT")
        print("Total Bill: $", total)
        print("Thank you for ordering!")
        break

    else:
        print("Invalid selection!")
