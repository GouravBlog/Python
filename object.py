# class abc:
#     name = "rahul"

#     def details(self) :
#      print(self)
    


# obj1 = abc()
# obj2 = abc()

# print(obj1.details())
# print(obj2.details())

# print(obj1.details())
# print(obj2.details())


# class details: 
#     color = "red"  #class attribute
      
#     def __init__(self,name,age):
#         self.name = name #instance attribute
#         self.age = age #instance attribute
    
#     def show(self):   #instance Method
#         print(f"My Name is {self.name} and my age is {self.age}")

#     @classmethod  #class Method
#     def hello(cls):
#         print(f"i am hello method {cls.color} ")

#     @staticmethod  #static method
#     def static():
#         print("static Method Call")



# person1 = details("vijay",23)
# person2 = details("vishal",34)

# print(person1.show())
# print(person2.show())

# print(person1.hello())

# print(person1.static())

# # print(person1.show())
# # print(person2.show())

# # print(person1.hello())

# print(person1.static())



# 4 pillors of oops

#1 Inheritance

# class Parent:
#     def __init__(self,name,age):
#         self.name  = name
#         self.age = age

#     def details(self):
#         print(f"My Name is {self.name} and my age is {self.age}")


# class Child(Parent):
#     def __init__(self, name, age,degree):
#         super().__init__(name,age)
#         self.degree = degree

#     def details(self):
#         print(f"my name is {self.name} my age is {self.age} and my degree is {self.degree}")
        


# # new = Parent("Vijay",23)
# # new1  =  Child("Vishal",21,"B.tech")

# # print(new1.details())
# # print(new.details())
# parent1 = Parent("Vishal",32)
# child1 = Child("Vijay",21,"MCA")

# print(parent1.details())
# print(child1.details())


#2. Multiple Inheritance

# class Factory:
#     name1 = "Factory1"

#     def __init__(self,name):
#         print("Factory Class Construtor")
#         self.name = name

# class MumbaiFactory:
#     name2 = "Factory2"

#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age = age

# class PuneFactory(MumbaiFactory,Factory):
#     name3 = "Factory3"

#     def __init__(self, name, age,color):
#         super().__init__(name, age)
#         self.color = color



# F1 =  PuneFactory("abc",34,"red")

# print(F1.color)

# Multilevel Inheritance

# class GrandParent:
#     def __init__(self,name):
#         self.name = name

#     def gp(self):
#         print("GP Method Call")

#     def show(self):
#         print(f"My Name is {self.name}")

# class Parent(GrandParent) :
#     def __init__(self, name,age):
#         super().__init__(name)
#         self.age = age

#     def show(self):
#          print(f"My Name is {self.name} and my age is {self.age}")

# class child(Parent):
#     def __init__(self, name, age,degree):
#         super().__init__(name, age)
#         self.degree = degree

#     def show(self):
#          print(f"My Name is {self.name} and my age is {self.age} and My Degree is {self.degree}")


# child1 = child("xyz",21,"B.tech")
# parent1 = Parent("abc",23)
# grandParent1 = GrandParent("vijay")


# # print(child1.name,child1.age,child1.degree)
# print(child1.gp())

# print(child1.show())
# print(parent1.show())
# print(grandParent1.show())




#2. Polymoerphism

# class ABC:
#     def show(self):
#         print("ABC Method Call")

# class XYZ:
#     def show(self):
#         print("XYZ Method Call")


# abc1 = ABC()
# xyz1 = XYZ()

# print(abc1.show())
# print(xyz1.show())


# 3. Incapsuation

# class Firstclass:
#     # a = 10 #public attribute
#     # _a = 10 #Protected attribute
#     __a = 30 # Private Attribute


#     def abc(self):
#         print("abc Method call")

#     def show(self):
#         print(self.__a)

#     def __details(self): #Privtae Method
#         print("Details Method")

#     def x(self):
#         self.__details()
        
        

# fc = Firstclass()


# print(fc.__details())

# class Secondclass:
#     b = 20

# fc = Firstclass()
# sc = Secondclass()

# # fc.a = 50

# # print(fc.__a)
# # print(sc.b)

# # fc.abc()
# fc.show()
# # fc.__details()
# fc.x()


# 4. abstraction

# from abc import ABC , abstractmethod


# class abstract(ABC):
#     @abstractmethod
#     def perametar(self):
#         pass

#     @abstractmethod
#     def area(self):
#         pass


# class Square(abstract):
#     pass

#     def perametar(self):
#         print("Perametar Method Inside Square class")

#     def area(self):
#         print("area Method Inside Square Class")

#     def abc(self):
#         print("Abc Class")

# class Circle(abstract):
#     pass

#     def perametar(self):
#         print("Perametar Method Inside Circle class")

#     def area(self):
#         print("area Method Inside Circle Class")

# circle1 = Circle()

# # print(circle1.area())

# square1 = Square()

# print(square1.abc())

# Dunder Methods

# class New:
#     def __init__(self,name,age):
#         print("I am a constructor Method")
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return "I am string method"
    
#     def normal(self):
#         return "sjkjd"
    
#     def __add__(self, other):
#         total = self.age

#         for i in other:
#             total += i.age

#         return f"The sum of age is {total}"


# new1 = New("Vishal",10)
# new2 = New("Vijay",32)
# new3 = New("rahul",23)
# new4 = New("abc",34)

# print(new1 + (new2 , new3,new4) )

# print(new1.normal())



# class ABC:
#     @property
#     def xyz(self):
#         print('XYZ Function call')


# obj1 =ABC()

# print(obj1.xyz)



# Decorators

# def decorate(func):
#     def wrapper(*args,**kwargs):
#         print('wrapper call before add function call')
#         func(*args,**kwargs)
#         print('wrapper call after add function call')

#     return wrapper

# @decorate
# def add(*args,**kwargs):
#     sum = 0
#     for i in args:
#         sum += i

#     print(sum,kwargs)

# add(23,2,45,36,437,a=23,b='vishal',c=True)

# for i in range(5):
#     if(i % 2 ==0):
#         print('even')
#     else :
#         print("odd")
    

# labels = ["even" if i % 2 == 0 else "odd" for i in range(5)]

# print(labels)

# even = {x:x*x for x in range(10) if x % 2 == 0}

# print(even)

# even = {x*x for x in range(20) if x % 2 == 0}

# print(even)

# def square(x):
#     print(x ** 2)

# square = lambda x : x**2

# print(square(4))

# even_odd = lambda x : "even" if x % 2 == 0 else "odd"

# print(even_odd(19))

# num = [2,3,4,5,6,12]

# double = map(lambda x : x * 2 ,num)

# print(list(double))

# num = [1,2,3,4,5,6,7,8,9,10]

# even = filter(lambda x : x % 2 != 0,num)

# print(list(even))

import math 


math.add()
math.multiply()