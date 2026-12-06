class Vehicles:
    def __init__(self,Wheels,Fuel,Water_Land_or_Air):
        self.wheels = Wheels
        self.fuel = Fuel
        self.WLA = Water_Land_or_Air
    def display(self):
        print(self.wheels)
        print(self.fuel)
        print(self.WLA)

class Planes(Vehicles):
    def __init__(self, Wheels, Fuel, Water_Land_or_Air, Wings, Airport):
        self.wings = Wings
        self.airport = Airport
        Vehicles.__init__(self,Wheels,Fuel,Water_Land_or_Air)
    # def display(self):
    #     print(self.wheels)
    #     print(self.fuel)
    #     print(self.WLA)
    #     print(self.wings)
    #     print(self.airport)
Boeing_737 = Planes("Aircraft Tires", "Jet A/A-1", "Air", "Aluminum", "London")

Boeing_737.display()        
            