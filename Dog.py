class Dog:
    animal = "Dog"
    def __init__(self, colour, breed):
        self.colour = colour
        self.breed = breed
    def display_details(self):
        print("Animal:",Dog.animal)
        print("Colour:",self.colour)
        print("Breed:",self.breed)
        print()
dog1 = Dog("Brown", "Labrador")
dog2 = Dog("Black", "Chihuahua")
dog1.display_details()
dog2.display_details()