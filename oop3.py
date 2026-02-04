# class Employee:
#     company_name='Quest' #Class Variable



    # def __init__(self,name,salary):
    #     self.name=name         #instance variable
    #     self.salary=salary
    # def details(self):
    #     print



# class Student:
#     college='Fathima arts and science'

#     def __init__(self,id,name,division): #instnace varaible
#         self.id=id
#         self.name=name
#         self.division=division


#     def details(self):
#         print(f'college :{self.college}\nid: {self.id}\nname: {self.name}\ndivision: {self.division}')

#     def study(self):
#         print('studdy.......')      

#     def play(self):
#         print('playing........')  

# vishag=Student(7854,'vishag','A')
# print(vishag.name)


# vishag.college='Royal arts and science'
# print(vishag.college)

# Student.college='Royal arts and science college'
# print(Student.college)

# #........DELETING..........del
# vishag=Student(7854,'vishag','A')
# del vishag.id
# print(vishag.id)

# del Student.college
# print(Student.college)


#.............LOCAL ATTRIBUTES.............
# class Bank:
#     bank_name='HDFC'
#     def __init__(self,name,account_number,phone,address,balance=0):
#         self.name=name
#         self.account_number=account_number
#         self.address=address
#         self.phone=phone
#         self.balance=balance


#     def get_details(self):
#         return f'name:{self.name}\naccount_number :{self.account_number}\naddress:{self.address}\nphone{self.phone}\nbalance{self.balance}'    

#     def deposit(self,amount):
#         self.balance += amount
#         print(f'deposit successful {self.balance}')


#     def withdraw(self,amount): #ammount temporary
#         if amount>self.balance:
#             print('insufficient balance')
#         else:    
#             self.balance -=amount
#         print(f'Withdraw successfully{self.balance}')

     
# Aswathy=Bank('Aswathy',123456789,'Bathery',6374456647,5000)

# print(Aswathy.get_details())
# print(Aswathy.deposit(5000))
# print(Aswathy.withdraw(5000))
# Aswathy.withdraw(11000)

# print(getattr(Aswathy,'address'))
# print(getattr(Aswathy,'account_nummber'))



# class Father:
#     pass

# class Mother:
#     pass

# class Child(Father,Mother):
#     pass




# class Parent:
#     def residency(self):
#         return 'Kerala'

# class Child1(Parent):
#     pass

# class Child2(Parent):
#     pass


# c1=Child1()
# c2=Child2()

# print(c1.residency())
# print(c2.residency())





       






