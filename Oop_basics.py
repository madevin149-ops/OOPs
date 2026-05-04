# 1: Basic Class and Object Creation
class Car:
    make = "Toyota"
    model = "Camry"
    year = 2024

my_car = Car()
print("--- Exercise 1 ---")
print(f"Make: {my_car.make}, Model: {my_car.model}, Year: {my_car.year}\n")


# 2: Methods in Class
class CarWithEngine:
    def start_engine(self):
        print("Vroom! The engine is starting.")

print("--- Exercise 2 ---")
engine_car = CarWithEngine()
engine_car.start_engine()
print()


# 3: Class with Constructor
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

print("--- Exercise 3 ---")
student1 = Student("Alice", 20)
print(f"Student: {student1.name}, Age: {student1.age}\n")


# 4: Single Inheritance Basic
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

class Dog(Animal):
    def __init__(self, name, species, breed):
        super().__init__(name, species)
        self.breed = breed

print("--- Exercise 4 ---")
my_dog = Dog("Buddy", "Canine", "Golden Retriever")
print(f"Name: {my_dog.name}, Species: {my_dog.species}, Breed: {my_dog.breed}\n")


# 5: Multiple Inheritance Basic
class Walker:
    def walk(self):
        print("Walking at a steady pace.")

class Runner:
    def run(self):
        print("Running at a fast pace.")

class Athlete(Walker, Runner):
    pass

print("--- Exercise 5 ---")
pro_athlete = Athlete()
pro_athlete.walk()
pro_athlete.run()
