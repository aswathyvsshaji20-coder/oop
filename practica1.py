# class Student:
#     def __init__(self,name,age,mark):
#         self.name=name
#         self.age=age
#         self.mark=mark

#     def get_details(self):
#         return f'name:{self.name}\nage:{self.age}\nmark:{self.mark}'

# Aswathy=Student('Aswathy',21,80)
# Darsana=Student('Darsana',27,85)  
# print(Aswathy.get_details()) 
# print(Darsana.get_details()) 



#2
# class Calculator:

#     def add(self,a,b):
#         return a+b
    
#     def sub(self,a,b):
#         return a-b
    
#     def mult(self,a,b):
#         return a*b
    
#     def div(self,a,b):
#         return a/b
    
# c=Calculator()   
# s=c.add(2, 4)
# s1=c.sub(4,6)
# s2=c.mult(7,6)
# s3=c.div(4,3)
# print(s)
# print(s1)
# print(s2)
# print(s3)


#3
# class BankAccount:
#     def __init__(self,account_holder,balance):
#           self.account_holder=account_holder
#           self.balance=balance

#     def deposit(self,amount):
#         self.balance=self.balance+amount
#         return self.balance

#     def withdraw(self,amount):
#         if amount>self.balance:
#             print("Insufficient balance")
#         else:    
#             self.balance-=amount
#             return self.balance   
#     def balance(self,balance):
#          return self.balance
# Aswathy= BankAccount('Aswathy',10000)
# print(Aswathy.deposit(20000))  
# print(Aswathy.withdraw(10000))     
           


#4
# class Employee:
#     def __init__(self,emp_name,emp_id,basic_salary):
#         self.emp_name=emp_name
#         self.emp_id=emp_id
#         self.basic_salary=basic_salary

#     def calculate_20_salary(self):
#         return (self.basic_salary*20)/100
    
#     def calculate_10_salary(self):
#         return (self.basic_salary*10)/100
    
# Aswathy=Employee('Aswathy',12345,20000)
# print(Aswathy.emp_name)
# print(Aswathy.emp_id)
# print(Aswathy.basic_salary) 

# print(Aswathy.calculate_20_salary())

        
         
         