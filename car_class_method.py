class Car:
    total_cars_made = 0
    
    def __init__(self, color):
        self.color = color
        Car.total_cars_made += 1
    
    # Instance method - needs a specific car (self)
    def paint(self, new_color):
        self.color = new_color  # Changes THIS specific car
    
    # Class method - works with the factory (cls)
    @classmethod
    def get_total_cars(cls):
        return cls.total_cars_made  # Returns factory data
    
    # Another class method example
    @classmethod
    def reset_counter(cls):
        cls.total_cars_made = 0  # Resets factory counter

# Using instance method (needs specific car)
my_car = Car("red")
my_car.paint("green")  # Paints my_car specifically

# Using class method (doesn't need specific car)
print(Car.get_total_cars())  # Works without any car instance
# Car.reset_counter()  # Resets the factory counter
Car.total_cars_made = 50
print(Car.total_cars_made)
print(my_car.total_cars_made) 
print(Car.get_total_cars())
Car.reset_counter()
print(Car.total_cars_made)
print(my_car.total_cars_made) 
print(Car.get_total_cars())