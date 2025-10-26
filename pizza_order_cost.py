# Python Pizza Order Cost Calculator

# 1. Get user inputs
size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of additional toppings: "))
distance = int(input("Enter delivery distance in miles: "))

# 2. Determine base price
if size == "small":
    base_price = 8
elif size == "large":
    base_price = 12
else:
    print("Invalid size entered.")
    base_price = 0

# 3. Calculate toppings cost ($1 each)
topping_cost = toppings * 1

# 4. Calculate delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# 5. Calculate total cost
total_cost = base_price + topping_cost + delivery_fee

# 6. Display result using an f-string
print(f"The total cost of your pizza order is: ${total_cost}")
