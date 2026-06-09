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

class Firstclass:
    # a = 10 #public attribute
    # _a = 10 #Protected attribute
    __a = 30 # Private Attribute


    def abc(self):
        print("abc Method call")

    def show(self):
        print(self.__a)

    def __details(self): #Privtae Method
        print("Details Method")

    def x(self):
        self.__details()
        

class Secondclass:
    b = 20

fc = Firstclass()
sc = Secondclass()

# fc.a = 50

# print(fc.__a)
# print(sc.b)

# fc.abc()
fc.show()
# fc.__details()
fc.x()