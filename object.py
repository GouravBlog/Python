# class abc:
#     name = "rahul"

#     def details(self) :
#      print(self)
    


# obj1 = abc()
# obj2 = abc()

# print(obj1.details())
# print(obj2.details())


# class details: 
#     color = "red"  #class attribute
      
#     def __init__(self,name,age):
#         self.name = name #instance attribute
#         self.age = age #instance attribute
    
#     def show(self):   #instance Method
#         print(f"My Name is {self.name} and my age is {self.age}")

#     @classmethod
#     def hello(cls):
#         print(f"i am hello method {cls.color}")

#     @staticmethod
#     def static():
#         print("static Method Call")



# person1 = details("vijay",23); 
# person2 = details("vishal",34)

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
        


# new = Parent("Vijay",23)
# new1  =  Child("Vishal",21,"B.tech")

# print(new1.details())
# print(new.details())


