class vehicles:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def action(self):
        print("Vehicle is moving")


class Bike(vehicles):
    def action(self):
        print("Ride")


class Car(vehicles):
    def action(self):
        print("Car is driving")


bike1 = Bike("Red", "Ducati")
car1 = Car("superwhite", "Toyota")


print("Bike color:", bike1.color)
print("Bike Bran:", bike1.brand)
bike1.action()


print("Car Color:", car1.color)
print("Car Brand:", car1.brand)
car1.action()
