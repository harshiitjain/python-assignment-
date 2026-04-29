class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling on the road")

def start_moving(vehicle):
    vehicle.move()

my_car = Car()
my_bike = Bicycle()

start_moving(my_car)
start_moving(my_bike)