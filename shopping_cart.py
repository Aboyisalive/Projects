def display_menu():
    print("\nPlease select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")

def display_cart(items, prices):
    if not items:
        print("\nYour shopping cart is empty.")
    else:
        print("\nThe contents of the shopping cart are:")
        for i, (item, price) in enumerate(zip(items, prices), 1):
            print(f"{i}. {item} - ${price:.2f}")

def main():
    items = []  # List to store item names
    prices = []  # List to store item prices
    
    print("Welcome to the Shopping Cart Program!")
    
    while True:
        display_menu()
        choice = input("Please enter an action: ")
        
        if choice == "1":
            item_name = input("What item would you like to add? ")
            try:
                item_price = float(input(f"What is the price of '{item_name}'? "))
                items.append(item_name)
                prices.append(item_price)
                print(f"'{item_name}' has been added to the cart.")
            except ValueError:
                print("Invalid price. Please enter a numeric value.")
        
        elif choice == "2":
            display_cart(items, prices)
            
        elif choice == "3":
            display_cart(items, prices)
            if items:
                try:
                    item_number = int(input("Which item would you like to remove? "))
                    if 1 <= item_number <= len(items):
                        removed_item = items.pop(item_number - 1)
                        removed_price = prices.pop(item_number - 1)
                        print(f"'{removed_item}' has been removed from the cart.")
                    else:
                        print("Invalid item number.")
                except ValueError:
                    print("Please enter a valid number.")
            
        elif choice == "4":
            total = sum(prices)
            print(f"The total price of the items in the shopping cart is ${total:.2f}")
            
        elif choice == "5":
            print("Thank you. Goodbye.")
            break
        
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
