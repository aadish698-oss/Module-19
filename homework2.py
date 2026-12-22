
def greet_customer():
    print("Welcome to the Art Supplies Store!")
    print("We're happy to help you today.")
greet_customer()

price = float(input("Enter the price per item: "))
item_count = int(input("Enter the number of items: "))
paid = float(input("Enter the amount paid: "))

def calculate_total(price, items):
    total = price * items
    return total

total_cost = calculate_total(price, item_count)
total_cost = round(total_cost, 2)

def calculate_change(paid, total):
    change = paid - total
    return change


def thank_you_message(items):
    if items > 10:
        return "Thank you for your large order!"
    else:
        return "Thank you for your order!"


change_due = calculate_change(paid, total_cost)
change_due = round(change_due, 2)


print("\n===== BILL =====")
print(f"Price per item: £{price}")
print(f"Items bought:   {item_count}")
print(f"Total cost:    £{total_cost}")
print(f"Amount paid:   £{paid}")
print(f"Change due:    £{change_due}")
print(thank_you_message(item_count))
print("================\n")
