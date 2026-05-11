# create class in OOPS

# class Details:
#     name = "rahul" #attribute

#     def hello(self): #methods
#         print("how are you") 

#     print("class is intialized")

# # call class and access attribute and method
# print(Details().name)

# Details().hello()

# create object

# class Details:
#     name = "rahul" #attribute

#     def hello(self): #methods
#         print("how are you") 


# obj = Details()

# print(obj.name)
# obj.hello()

# constructor
# class Factory:
#     def __init__(self, material, zips,pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets
    
#     def show(self):
#         print(f"your objects details are {self.material}, {self.pockets}, {self.zips}")
        

# reebock = Factory("leather",3,2)

# campus = Factory("nylon",3,3)

# print(reebock.material)
# print(campus.zips)
# reebock.show()


# Attribute types
# class Animal:
#     name = "lion" #class attribute

#     def __init__(self,age):
#         self.age = age #instance attribute
    
#     def show(self): #instance method
#         print(f"it will target to object location{self.name}, {self.age}")

#     @classmethod
#     def hello(cls):
#         print("it will target to class location")


#     @staticmethod
#     def static():
#         print("i am a common method")


# obj = Animal(12)

# obj.show()
# obj.hello()
# obj.static()


# inheritance
# class Factorymumbai: #parent class
#     a = "I am an attribute mentioned insdie factory"

#     def hello(self):
#         print("hello i am a method inside factory")

# class Factorypune(Factorymumbai): #child class
#     pass

# obj = Factorymumbai()

# obj2 = Factorypune()
# obj2.hello()

# # constructor inheritance
# class Animal:
#     def __init__(self,name):
#         self.name = name
    
#     def show(self):
#         print(f"Hello my name is {self.name}")

# class Human(Animal):
#     pass


# person1 = Human("Rahul") #instance of the human class
# person1.show()

# Animal1 = Animal("Lion") #instance of animal class
# Animal1.show()


# constructor inheritance
# # super
# class Animal:
#     def __init__(self,name):
#         self.name = name
    
#     def show(self):
#         print(f"Hello my name is {self.name}")

# class Human(Animal):
#     def __init__(self, name,age):
#         super().__init__(name)
#         self.age = age
    
#     def show(self):
#         print(f"Hello my name is {self.name}, {self.age}")



# person1 = Human("Rahul",24) #instance of the human class
# person1.show()

# Animal1 = Animal("Lion") #instance of animal class
# Animal1.show()

# mulitple inheritance
# class Animal:
#     def __init__(self,name):
#         self.name = name

# class Human:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# class Robots(Human,Animal):
#     pass




# obj = Robots("Rahul",24)

# multilevel inheritance

# class Factory:
#     def __init__(self,material,zips):
#         self.material = material
#         self.zips = zips

# class DelhiFactory(Factory):
#     def __init__(self, material, zips,color):
#         super().__init__(material, zips)
#         self.color = color

# class PuneFactory(DelhiFactory):
#     def __init__(self, material, zips, color,pockets):
#         super().__init__(material, zips, color)
#         self.pockets = pockets


# obj = PuneFactory()


# Polymorphism
# class Animal:
#     def show():
#         print("hii i am animal class")

# class Human(Animal):
#     def show(self):
#         print("i am human class")


# obj = Human()
# obj.show()

# class Animal:
#     def show(self):
#         print("hii i am animal class")

# class Human:
#     def show(self):
#         print("i am human class")


# obj = Human()
# obj2=Animal()
# obj.show()
# obj2.show()

# Encapsulation
# public 
# class Factory:
#     a = "pune"

#     def show(self):
#         print("Hello i am pune factory")

# class Bhopal(Factory):
#     def show2(self):
#         print(super().a)


# obj = Bhopal()
# obj.show2()

# protected
# class Factory:
#     _a = "pune"

#     def show(self):
#         print("Hello i am pune factory")

# class Bhopal(Factory):
#     def show2(self):
#         print(super()._a)


# obj = Bhopal()
# obj.show2()


# private
# class Factory:
#     __a = "pune"

#     def __show(self):
#         print("Hello i am pune factory")

# class Bhopal(Factory):
#     def __show2(self):
#         print(super().__a)


# obj = Bhopal()
# obj.show2()

# example
# class Factory:
#     __a = "pune"

#     def show(self):
#         print(Factory.__a)

# obj = Factory()
# obj.show()

# Abstraction
# use abstraction you need to import Abstract library
# from abc import ABC, abstractmethod

# class abstract(ABC):
#     @abstractmethod
#     def perimeter(self):
#         pass

#     @abstractmethod
#     def area(self):
#         pass


# class square(abstract):
#     def __init__(self,side):
#         self.side = side

# class Circle(abstract):
#     def __init__(self,radius):
#         self.radius=radius
#         print(self.radius)
        
#     def perimeter(self):
#         print("i have created")

#     def area(self):
#         print("i am created to")

# obj = Circle(7)     


#Dunder method
# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age =age
    
#     def __str__(self):
#         return f"hello how are you and your name is {self.name}"

#     # for adding age
#     def __add__(self, other):
#         return f"i am adding ages: {self.age + other.age}"

# obj = Animal("Lion",15) 
# obj2 = Animal("tiger",16)
# print(obj+obj2)


class Animal:
    def __init__(self,name,age):
        self.name=name
        self.age =age
    
    def __str__(self):
        return f"hello how are you and your name is {self.name}"

    # for adding age
    def __add__(self, other):
        sum = 0
        for i in other:
            sum = sum + i.age
        return f"i am adding ages: {self.age + sum}"

obj = Animal("Lion",15) 
obj2 = Animal("tiger",16)
obj3 = Animal("mockey",10)
# we sending two object in form of tupple
print(obj+(obj2,obj3))
