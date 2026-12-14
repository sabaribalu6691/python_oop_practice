class Bike:
    wheels = 2
    def __init__(self, bike_name, sound):
        self.bike_name = bike_name
        self.sound = sound
        self.speed = 0

    def honk(self):
        print(self.bike_name, "says", self.sound)

    def accelerate(self,amount):
        self.speed = self.speed + amount

    def brake(self, amount):
        if amount > self.speed:
            self.speed = 0
        else:
            self.speed = self.speed - amount
        
class ElectricBike(Bike):
    def __init__(self, bike_name, sound, battery):
        super().__init__(bike_name, sound)
        self.battery = battery

    def accelerate(self,amount):   
        if self.battery < 10:
            raise ValueError("Battery low, please charge")
        else:
            super().accelerate(amount)



motorbike = Bike("Pulsar", "krrumm")
ebike = ElectricBike("TVS IQUBE", "zikk", 90)
print(motorbike.wheels, ebike.wheels)
Bike.wheels = 3
print(motorbike.wheels, ebike.wheels)
motorbike.honk()
ebike.honk()
motorbike.accelerate(10)
print(motorbike.speed)
ebike.accelerate(100)
print(ebike.speed)
ebike.battery = 9
try:
    ebike.accelerate(50)
except ValueError as e:
    print(e)
print("Ride continues")
motorbike.bike_name = "pulsar NS200"
motorbike.honk()
ebike.honk()
    
ebike.brake(30)
print(ebike.speed)
