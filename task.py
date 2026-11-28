import sys

App_Name = "Service order system"
Line = "=" * 50
print(f"{Line:^60}")
print(f"{App_Name:^60}")
print(f"{Line:^60}")

customer_name = input("Please Enter Your Name: ")
phone = input("Please Enter Your Phone Number: ")
phone = phone.replace("-", "").replace(" ", "")
if len(phone) != 11 or not phone.isdigit():
    print("Invalid Phone Number, Must be 11 Digits")
    sys.exit()
area = input("please Enter your area: ")
hours = int(input("Please Enter Hours of work you want: "))

ac_service = 1000
ac_additional = 800
if hours <= 1:
    ac_price = ac_service
else:
    ac_price = ac_service + (hours - 1) * ac_additional

carpenter_service = 1200
carpenter_additional = 800
if hours <= 1:
    carpenter_price = carpenter_service
else:
    carpenter_price = carpenter_service + (hours - 1) * carpenter_additional

electrician_service = 1500
electrician_additional = 900
if hours <= 1:
    electrician_price = electrician_service
else:
    electrician_price = electrician_service + (hours - 1) * electrician_additional

print(f"{Line:^60}")
print("Select Your Service")
print("1. AC Service - 1000, Additional Hours 800")
print("2. Carpenter - 1200, Additional Hours 800")
print("3. Electrician - 1500, Additional Hours 900")
print(f"{Line:^60}")

choice = int(input("Please Select Your Service: "))

if choice == 1:
    price = ac_price
elif choice == 2:
    price = carpenter_price
elif choice == 3:
    price = electrician_price
else:
    print("Invalid Selection")
    sys.exit()

print(f"{Line:^60}")
print(f"Thankyou for Your Order {customer_name}")
print(f"Our Representative will arrive to {area}")
print(f"your contact no is {phone}")
print(f"Your total Bill payable is : {price:,}")
print(f"{Line:^60}")
