# from abc import ABC,abstractmethod
# class ATM(ABC):
#     @abstractmethod
#     def withdraw(self):
#         print('testing............')
#     @abstractmethod
#     def EnterPin(self):
#         pass
#     def deposite(self):
#         pass
# class NewversionATM(ATM):
#     def withdraw(self):
#         print('you can withdraw cash')

#     def EnterPin(self):
#         print('you can enter pin')
#     def pingeneration(self):
#         print('genearte new pin')

# a=NewversionATM()



# class Car(ABC):
#     @abstractmethod
#     def start(self):
#         print('Starting')
#     @abstractmethod
#     def stop(self):
#         print('Stoping')
#     def acceleration(self):
#         print('Accelerating')
#     def Braking(self):
#         print('braking')

# class Jeep(Car):
#     def start(self):
#         pass
 
#     def milage(self):
#         print('Milage')
    

# c=Jeep()


# from abc import ABC,abstractmethod
# class Computer(ABC):
#     @abstractmethod
#     def name_detail(self,name):
#         pass
        
#     @abstractmethod
#     def details(self,os):
#         pass
       
# class Phone(Computer):
#     def __init__(self,name,os):
#         self.name=name
#         self.os=os
        
#     def name_detail(self, name):
#         self.name=name
#         print("name:",self.name)
#     def details(self,os):
#         self.os=os
#         print("OS:",self.os)

# p1=Phone('lenovo','window')

# p1.name_detail('lenovo')  
# p1.details('windows')



        

# from abc import ABC,abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self,amount):
#         pass
#     @abstractmethod
#     def reciept(self):
#         pass
# class Credit(Payment):
#     def pay(self,amount): 
#         print(amount,'is credited')
#     def reciept(self):
#         print("credit card payment successfull")
    
# class UPI(Payment):
#     def pay(self,amount):
#         print(amount,"is using UPI")
#     def reciept(self):
#         print("UPI successfully")
    
# s1=Credit()
# s1.pay(2000)
# s1.reciept()

# s2=UPI()
# s2.pay(4000)
# s2.reciept()


# from abc import ABC,abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
#     @abstractmethod
#     def stop(self):
#         pass
# class Car(Vehicle):
#     def start(self):
#         print("Car started")
#     def stop(self):
#         print("Car stoped")

# c1=Car()
# c1.start()
# c1.stop()