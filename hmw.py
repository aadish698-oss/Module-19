# Step 1: Create the change function
def calculate_change(paid, price):
    change = paid - price
    return change

# Step 2: Set up ticket price and valid coins
ticket_price = 30
valid_coins = [1, 5, 10, 20, 25]
print("=== Parking Ticket Payment Helper ===")
print(f"Ticket price: {ticket_price}")
print(f"Accepted coins: {valid_coins}")

# Step 3: Create starting counters
total_inserted = 0
coins_inserted = 0

# Step 4: Start the while loop
while True:
    coin = int(input("Insert a coin: "))
    
    # Step 5: Skip invalid coins with continue
    if coin not in valid_coins:
        print("Invalid coin! Please try again.")
        continue
    
    # Step 6: Add valid coins
    total_inserted += coin
    coins_inserted += 1
    print(f"Coin accepted. Total so far: {total_inserted}")
    
    # Step 7: Stop the loop with break
    if total_inserted >= ticket_price:
        print("Payment complete!")
        break

# Step 8: Use pass when no change is needed
change_due = calculate_change(total_inserted, ticket_price)
if change_due == 0:
    pass
else:
    print(f"Change due: {change_due}")

# Step 9: Print the final summary
print("\n===== Payment Summary =====")
print(f"Ticket price: {ticket_price}")
print(f"Coins inserted: {coins_inserted}")
print(f"Total paid: {total_inserted}")
print(f"Change: {change_due}")
print("Thank you for your payment!")
