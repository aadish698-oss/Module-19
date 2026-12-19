
under5 = 0
fiveTo10 = 0
tenTo20 = 0
twentyTo50 = 0
over50 = 0
totalAll = 0


while True:
    print("\n--- New Customer ---")
    
    item_count = int(input("How many items does this customer have? "))
    
    # Part 3: continue if the item count is not a positive number
    if item_count <= 0:
        print("⚠️ Invalid number — skipping this customer")
        continue
    
    customer_total = 0
    
    
    i = 0
    while i < item_count:
        price = float(input(f"Enter price of item {i+1}: £"))
        
        if price <= 0:
            print("⚠️ Price must be positive — try that item again")
            continue
        
        customer_total += price
        totalAll += price
        
       
        if price < 5:
            under5 += 1
        elif price < 10:
            fiveTo10 += 1
        elif price < 20:
            tenTo20 += 1
        elif price < 50:
            twentyTo50 += 1
        else:
            over50 += 1
        
        i += 1
    
    print(f"Customer total: £{customer_total:.2f}")
    
    another = input("Is there another customer? (y/n) ").lower()
    if another != 'y':
        break


print("\n" + "=" * 40)
print("PRICE BAND REPORT")
print("=" * 40)

bands = [
    ("Under £5", under5),
    ("£5–£10", fiveTo10),
    ("£10–£20", tenTo20),
    ("£20–£50", twentyTo50),
    ("Over £50", over50)
]

for name, count in bands:
    bar = "#" * count
    print(f"{name:<12} | {bar}  ({count})")

print("=" * 40)
print(f"GRAND TOTAL: £{totalAll:.2f}")
print("=" * 40)
