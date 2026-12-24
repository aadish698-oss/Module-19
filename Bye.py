valid = False
while not valid:
    try:
        n = int(input("Enter a number :"))
        print("Bye")
        valid = True
    except ValueError:
        print("Invalid")