class parrot :
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("The parrot name is", self.name)
        print("The parrot age is", self.age)
    def sing(self, song):
        print("The parrot sings", song)
    def dance(self):
        print("The parrot is dancing")
p1 = parrot("Polly", 2)
p2 = parrot("Mango", 2)
p1.display()
p2.display()
print("The species of the parrot is", p1.species)
p1.sing("Happy Birthday")
p2.dance()