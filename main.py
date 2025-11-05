# ---------- BASE CLASS: VEHICLE ----------
class Vehicle:
    def __init__(self, brand, model, year):
        # common attributes every vehicle has
        self.brand = brand
        self.model = model
        self.year = year

    # ---- common behaviour ----
    def start(self):
        print("Vehicle is starting")

    def stop(self):
        print("Vehicle is stopping")


# ---------- DERIVED CLASS #1: CAR ----------
# Inherits everything from Vehicle and adds car-specific attributes
class Car(Vehicle):
    def __init__(self, brand, model, year, number_of_doors, number_of_wheels):
        super().__init__(brand, model, year)   # call parent constructor
        self.number_of_doors = number_of_doors  # car-specific attribute
        self.number_of_wheels = number_of_wheels


# ---------- DERIVED CLASS #2: BIKE ----------
# Inherits from Vehicle and adds bike-specific attributes
class Bike(Vehicle):
    def __init__(self, brand, model, year, number_of_wheels):
        super().__init__(brand, model, year)   # call parent constructor
        self.number_of_wheels = number_of_wheels


# ---------- USAGE / DEMONSTRATION ----------
# Create concrete objects
car = Car("Ford", "Focus", 2008, 5, 4)
bike = Bike("Honda", "Scoopy", 2011, 2)

# Show internal dictionaries (all attributes inherited + own)
print(car.__dict__)
print(bike.__dict__)

# Inherited behaviour works on both subclasses
car.start()   # prints "Vehicle is starting"
bike.start()  # prints "Vehicle is starting"
