def calculate_change(paid,price):
    change = paid - price
    return change
snack_price = 25
print("Snack Vending Machine")
print(f"This snack cost {snack_price} units.")
print("Accepted coins : 2, 5, 10, 25")
total_inserted = 0
coins_inserted = 0
while True:
    coin = int(input("Insert a coin (2,5,10,25):"))
    if coin != 2 and coin != 5 and coin != 10 and coin != 25:
        print("Invalid coins, try another one")
        continue
    total_inserted += coin
    coins_inserted += 1
    print(f"Inserted {coin}. Total so far: {total_inserted}")
    if total_inserted >= snack_price:
        print("Coins needed reached")
        break
change_due = calculate_change(total_inserted, snack_price)
print("Dispensing your snack")
if change_due == 0:
    pass
else:
    print(f"Here is your change : {change_due} units")

print("Snack Receipt")
print("Snack rpice:", snack_price)
print("Coins Inserted", coins_inserted)
print("Total Paid", total_inserted)
print("Change Given:", change_due)
print("Thanks your for buying")



