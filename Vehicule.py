class Vehicule:
    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
modelX=Vehicule(240,18)
print("Model X has a max speed of",modelX.max_speed)
print("and a mileage of",modelX.mileage)