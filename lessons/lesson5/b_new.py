class Student:
    def __init__(self, name, age, klass):
        self.name = name
        self.age = age
        self.klass = klass

    def __str__(self):
        return f"Имя: {self.name} \nВозраст: {self.age} \nКласс: {self.klass}"






a = Student('Ivan', 15, 9)
b = Student('Vsevolod', 18, 11)

print(b)


