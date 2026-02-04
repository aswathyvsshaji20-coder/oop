#METHOD OVERLOADING
# class Calc:
#     def __init__(self,num1,num2,num3):
#         self.num1=num1
#         self.num2=num2
#         self.num3=num3


#     def add(self):
#         return self.num1 + self.num2
    
#     def add(self):
#         return self.num1 + self.num2 + self.num3
    
# c=Calc(2,5,8)
# # c=Calc(2,4)
# print(c.add())


# #OVERIDING
# class Payment:
#     def __init__(self,ammount):
#         self.ammount=ammount

#     def process_payment(self):
#         print("process generic payment")

#     def peyment_reciept(self):
#         print(f"Payment of{self.ammount} completed")

# class UPI(Payment):
#     def process_payment(self):
#         print(f"processing UPI payment of{self.ammount}")

# gpay=UPI(10000)
# gpay.process_payment()

       
# class Card(Payment):
#     def process_payment(self):
#      super().process_payment()
#      print (f'processing Card payment of{self.ammount}') 

# gpay=Card(1000)
# gpay.process_payment()


# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
    
#     def details(self):
#         print(self.name)
#         print(self.age)

# class Teacher(Person):
#     def __init__(self, name, age,place):
#         super().__init__(name, age)
#         self.place=place
#     def details(self):
#         print(self.name)
#         print(self.age)
#         print(self.place)

# T=Teacher('Aswathy',21,'Bthery')
# T.details()        