try:
    num1 = int(input("Enter the first number:"))
    num2 = int(input("Enter the second number:"))
    result = num1/num2
    print("Result is", result)
except ZeroDivisionError:
    print("Division by zero isnt possible")
except ValueError:
    print("Please print a valid number")
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This will process no matter what")