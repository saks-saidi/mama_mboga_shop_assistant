# 1.  Welcome message with the shop name
shop_name = "Organics"
print(f"Welcome to {shop_name} stores shop")

# 2. Store 5 items and their prices in variables
item_name01, item_price01 = "eggs_tray", 550 
item_name02, item_price02 = "brocolli_kg", 240
item_name03, item_price03 = "ground_mutton_kg", 680
item_name04, item_price04 = "cauliflower", 300
item_name05, item_price05 = "celtic_salt", 450

print(f"{item_name01}: KES {item_price01}")
print(f"{item_name02}: KES {item_price02}")
print(f"{item_name03}: KES {item_price03}")
print(f"{item_name04}: KES {item_price04}")
print(f"{item_name05}: KES {item_price05}")

# 3. Ask the customer for their name and greet them
customer_name = input("What is your name: ")
print(f"Karibu, {customer_name} to Organics stores.")

# 4. Ask which item they want and how many. Work out the total and print
item_wanted = input("Which item do you want: ")
item_quantity = int(input("How many do you want: "))

total_price = item_quantity * item_price01 if item_wanted == item_name01 else \
              item_quantity * item_price02 if item_wanted == item_name02 else \
              item_quantity * item_price03 if item_wanted == item_name03 else \
              item_quantity * item_price04 if item_wanted == item_name04 else \
              item_quantity * item_price05 if item_wanted == item_name05 else 0
print(f"The total price for {item_quantity} {item_wanted} is KES {total_price}")
