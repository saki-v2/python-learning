class Car:
    def __init__(self, brandName, carModel, carClass):
        self.brandName = brandName
        self.carModel = carModel
        self.carClass = carClass
        self.isEngineOn = False

    def brake(self):
        print(f"{self.brandName} {self.carModel} is Braking")

    def accelerate(self):
        print(f"{self.brandName} {self.carModel} is Accelerating")

    def openDoor(self):
        print(f"{self.brandName} {self.carModel} Opening Doors")

    def closeDoor(self):
        print(f"{self.brandName} {self.carModel} Closing Doors")

    def startEngine(self):
        self.isEngineOn = True
        print(f"{self.brandName} {self.carModel} is Starting Engine")

car1 = Car("Mercedes", "Kompressor", "C class")
car2 = Car("Toyota", "Corolla", "B class")
car3 = Car("Subaru", "Impreza", "D class")

car1.closeDoor()
car2.startEngine()
car3.brake()
