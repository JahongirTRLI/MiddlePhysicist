class Dog:
    def __init__(self, name, breed, age, address="uknown"):
        self.name = name
        self.breed = breed
        self.age = age
        self.address = address


    def __str__(self):
        print("-" * 15 + "DOG INFO:" + "-" * 15)
        return f'Name: {self.name} \nBreed: {self.breed} \nAge: {self.age} \nAdress: {self.address}'

    def hello(self):
        print(f"Wow-wow. My name is {self.name}")

    def human_age(self):
        print(f"My human age is: {7 * self.age}")


d1 = Dog('Sharik', 'Pooch', 4)
d2 = Dog("Muhtar", "Shepherd", 7)
d3 = Dog("Balto", "wolf-dog", 4, "Alaska")

d1.hello()

d2.hello()

d3.hello()
d3.human_age()
