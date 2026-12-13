app_name = "Bill Calculator"
line = "=" * 50

print(line)
print(f'{app_name:^50}')
print(line)

unit = int(input("Enter consumed units: "))
unit_price = 40
print(f"Price per Unit: {unit_price}")

total_bill = unit * unit_price

if unit > 500:
    total_bill = total_bill + 1000

print(f'Your Total Bill is: {total_bill:,}')