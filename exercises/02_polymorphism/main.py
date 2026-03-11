class Animal:
    def speak(self):
        raise NotImplementedError

class Dog(Animal):
    def speak(self):
        return "Guau!"

class Cat(Animal):
    def speak(self):
        return "Miaau!"

animals = [Dog(), Cat()]
for a in animals:
    print(a.speak())
