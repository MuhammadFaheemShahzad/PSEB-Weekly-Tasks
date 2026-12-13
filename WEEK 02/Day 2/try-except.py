money = 500
friends = 0

try:
    share = money / friends
    print(f"Each friend gets Rs {share}")
except ZeroDivisionError:
    print(f"Cannot divide by zero")

print(f"Program finished")