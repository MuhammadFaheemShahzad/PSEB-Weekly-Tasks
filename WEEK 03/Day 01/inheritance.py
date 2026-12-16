
class Vehicles:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def action(self):
        print(f"Vehicle is moving")


class Bike(Vehicles):
    def action(self):
        print(f"Ride")


class Car(Vehicles):
    def action(self):
        print(f"Car is driving")


bike1 = Bike("Red", "Ducati")
car1 = Car("Super White", "Toyota")

print(f"Bike color: {bike1.color}")
print(f"Bike brand: {bike1.brand}")
bike1.action()

print()

print(f"Car color: {car1.color}")
print(f"Car brand: {car1.brand}")
car1.action()