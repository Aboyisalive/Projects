# Get input from the user
price_child = float(input("Enter the price of a child's meal: "))
price_adult = float(input("Enter the price of an adult's meal: "))
num_children = int(input("Enter the number of children: "))
num_adults = int(input("Enter the number of adults: "))

# Calculate the subtotal
subtotal = (price_child * num_children) + (price_adult * num_adults)
print(f"Subtotal: ${subtotal}")

# Get the sales tax rate and calculate the sales tax
sales_tax_rate = float(input("Enter the sales tax rate (e.g., 6 for 6%): "))
sales_tax = subtotal * (sales_tax_rate / 100)
print(f"Sales Tax: ${sales_tax}")

# Calculate the total price
total_price = subtotal + sales_tax
print(f"Total Price: ${total_price}")

# Get the payment amount and calculate the change
payment_amount = float(input("Enter the payment amount: "))
change = payment_amount - total_price
print(f"Change: ${change}")
