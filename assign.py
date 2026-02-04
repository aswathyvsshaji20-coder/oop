# 1
# class Student:
#     def __init__(self,name,roll_no):
#         self.name=name
#         self.roll_no=roll_no
#     def details(self):
#         print('name:',self.name)
#         print('roll_no:',self.roll_no)
# Aswathy=Student('Aswathy',2345)
# Aswathy.details()

# 2
# class Employee:
#     def __init__(self,employee,salary):
#         self.employee=employee
#         self.salary=salary

#     def details(self):
#         print('employee:',self.employee)
#         print('salary:',self.salary)
# emp=Employee('Darsana',10000)
# emp.details()


# 3
# class BankAccount:
#     def __init__(self,balance):
#         self.balance=balance


#     def deposit(self,deposit_amt):
#         self.balance=self.balance+deposit_amt
#         print(deposit_amt,'deposit successfully')

#     def withdraw(self,withdraw_amt):
#         if withdraw_amt<self.balance:
#             self.balance=self.balance-withdraw_amt
#         print(withdraw_amt,'withdraw successfully')
#         print(self.balance)
           
# s1=BankAccount(10000)
# s1.deposit(5000)
# s1.withdraw(3000)

# 4
# class User:
#     def __init__(self,password):
#         self.__password=password
#         print('Password updated successfully')
# s1=User(23456789)

# 5
# class Product:
#     def __init__(self,amount):
#         self.amount=amount
    
#     def discunt(self,dis_amount):
#         self.amount=self.amount-dis_amount
#         print(self.amount)
# dress=Product(1000)
# dress.discunt(50)


# 6
# class Car:
#     count=0
#     def __init__(self):
#         Car.count=Car.count+1
     
# c1=Car()
# c2=Car()
# print(Car.count)      

# 7
# class College:
#     def __init__(self):
#         self.college_name='Nilgiri college of arts and science'
# c1=College()
# print(c1.college_name)

#8
# class Book:
#     def __init__(self,name,Author):
#         self.name=name
#         self.Author=Author
# b=Book('self love','Aswathy')
# print(getattr(b,"name"))
# print(getattr(b,"Author"))
        
#9
# class Employee:
#     def __init__(self,emp_id,emp_name):
#         self.emp_id=emp_id
#         self.name=emp_name
    
# e=Employee(12343,'Aswathy')
# print(hasattr(e,'emp_id'))
# print(hasattr(e,'name'))
# print(hasattr(e,'salary'))        


#10
# class Student:
#     def __init__(self,name,roll_no):
#         self.name=name
#         self.roll=roll_no
# s1=Student('Aswathy',12234)
# setattr(s1,'age',21)
# setattr(s1,'place','Calicut')
# print(s1.age)
# print(s1.place)
        

#11
# class Student:
#     def __init__(self,name,place):
#         self.name=name
#         self.place=place
# s1=Student('Aswathy','Bathery')
# delattr(s1,'place')
# print(s1.name)
# print(s1.place)


#12
# class Person:
#     def __init__(self,name):
#         self.name=name
    
#     def person_details(self):
#         print('The person name:',self.name)

# class Employee(Person):
#     def __init__(self, name,employee_id,company):
#         super().__init__(name)
#         self.id=employee_id
#         self.company=company
    
#     def emp_details(self):
#         print(f'id:{self.id}\ncompany:{self.company}')

# p=Employee('Aswathy',23,'Infosys')
# p.person_details()
# p.emp_details()      

#13
