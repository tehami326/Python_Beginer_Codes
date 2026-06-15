# class Point:
#     def draw(self):
#         print("drawing")
#     def move(self):
#         print("moving")


# point1=Point()
# point1.draw()

# point2 = Point()
# point2.move()

# class Person:
#     def __init__(self,name):
#         self.name = name
        
#     def talk(self):
#         print(f"Talking was started by {self.name}")

# person1 = Person("Tehami")
# person1.talk()

# person2 = Person("Bob")
# person2.talk()

class Mammal:
    def walk(self):
        print("walking")

class Dog(Mammal):
    def barks(self):
        print("dog barks")

dog1 = Dog()
dog1.barks()
