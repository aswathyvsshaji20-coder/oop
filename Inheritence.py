# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def details(self):
#        print( f'name:{self.name}\nage:{self.age}')
# class Student(Person):
#     def __init__(self,name,age,rollno):
#         super().__init__(name,age)
#         self.rollno=rollno
        

#     def student_details(self):
#         print (f'name:{self.name}\nage:{self.age}\nrollno{self.rollno}')
# Aswathy=Student('Aswathy',21,2222)
# Aswathy.student_details()



# class Vehicle:
#     def __init__(self,brand):
#         self.brand=brand

#     def start(self):
#         print(self.brand,'vehicle is starting')
    
# class Car(Vehicle):
#     def __init__(self, brand,model):
#          super().__init__(brand)
#          self.model=model

#     def show_details(self):
#         print( f'brand:{self.brand}\nmodel:{self.model}')


# Mahendra=Car('Mahendra','Thar')
# Mahendra.start()
# Mahendra.show_details()
        


# class Employee:
#     def __init__(self,emp_id,name):
#         self.emp_id=emp_id
#         self.name=name
    
#     def display_employee(self):
#         print(f'emp_id:{self.emp_id}\nname:{self.name}')

# class Developer(Employee):
#     def __init__(self, emp_id, name,programming_language):
#         super().__init__(emp_id, name)
#         self.programming_language=programming_language

    
#     def display_developer(self):
#         print(f'emp_id:{self.emp_id}\nname:{self.name}\nprogramming_language:{self.programming_language}')

# Arjun=Developer(12345,'Arjun','Python')      
# Arjun.display_developer()  
# Arjun.display_employee()




# class Animal:

#     def make_sound(self):
#         print('sound')

# class Dog(Animal):
#     def dog_sound(self):
#         print("Bow bow bowwwwwwww")

# Jacky=Dog()
# Jacky.dog_sound()
# Jacky.make_sound()
        



# class BankAccount:
#     def __init__(self,balance):
#         self.balance=balance

#     def show_balance(self):
#         print(f"balance:{self.balance}")

# class SavingAccount(BankAccount):
#     def add_interest(self,interest):
#         self.balance+=interest
#         print(f'balancce:{self.balance}')

# s=SavingAccount(30000)
# s.add_interest(10)
# s.show_balance
        


# class Shape:
#     def display_shape(self):
#         print("The shape is Rectangle")  
# class Rectangle(Shape):
#     def __init__(self,length,width):
#         super().__init__()
#         self.length=length
#         self.width=width

#     def calculate_area(self):
#         print(self.length*self.width)    

# R=Rectangle(8,4)
# R.display_shape()
# R.calculate_area()





# class Teacher:
#     def __init__(self,name,subject):
#         self.name=name
#         self.subject=subject

#     def display_teacher(self):
#         print('The class teacher')


# class MathTeacher(Teacher):
#     def __init__(self, name, subject,experience_year):
#         super().__init__(name, subject)   
#         self.experience_year=experience_year     
#     def display_experience(self):
#         print('Display experience:',self.experience_year)


# T=MathTeacher('Aswathy','Science',5)
# T.display_teacher()
# T.display_experience()


        
#8
# class Account:
#     def __init__(self,account_number):
#         self.account=account_number

#     def display_account(self):
#         print(f'Account Number:,{self.account}')

# class Currentaccount(Account):
#     def __init__(self, account_number,overdraft_limit):
#         super().__init__(account_number)
#         self.overdraft_limit=overdraft_limit

#     def display_limit(self):
#         print('Overdraft Limit:',self.overdraft_limit)

# a1=Currentaccount(1234567,60000)
# print(a1.account)
# a1.display_account()
# a1.display_limit()
        


#9
# class Device:
#     def __init__(self,device_name):
#         self.device=device_name

#     def power_on(self):
#         print(self.device,'power on')

# class Mobile(Device):
#     def __init__(self, device_name,brand):
#         super().__init__(device_name)
#         self.brand=brand

#     def call(self):
#         print('call the',self.brand)

# m=Mobile('Redmi 12','redmi')
# m.call()
# m.power_on()


#10
# class Book:
#     def __init__(self,tittle,author):
#         self.tittle=tittle
#         self.author=author
    
#     def display_book(self):
#         print(f'The book tittle is:{self.tittle}')
#         print('The book Author is:',self.author)

# class Ebook(Book):
#     def __init__(self, tittle, author,file_size):
#         super().__init__(tittle, author)
#         self.file=file_size

#     def display_ebook(self):
#         print(self.file)

# b=Ebook("The Alchemist",'Paulo Coelho','1.2 - 1.8 MB')
# b.display_book()
# b.display_ebook()