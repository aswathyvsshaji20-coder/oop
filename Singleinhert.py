# class Parent:
#     def __init__(self,name):
#         self.name=name
        
#     def job(self):
#         return 'software engineer' 

# class Child(Parent):
#     pass

# boy=Child('Aswathy')
# print(boy.job())
# print(boy.name)


# class Parent:
#     def __init__(self,name,div):
#         self.name=name
#         self.div=div

#     def detail(self):
#         print(f'name:{self.name}\ndiv:{self.div}')

# class Child(Parent):
#     def hello(self):
#         print("helloooo")  

# Aswathy=Child('Aswathy','c')   
# Aswathy.detail()      
# Aswathy.hello() 



# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def show_details(self):
#         print('Name:',self.name)
#         print('Age:',self.age)

#     def role(self):
#         print('Role: Person')

# class Student(Person):
#     def __init__(self, name, age,student_id):
#         #Calling parent class constructor
#         super().__init__(name, age)   
#         self.student_id=student_id     

#     def show_student_details(self):
#         print("Student_id:",self.student_id)
    
#     # Method Overiding
#     def role(self):
#         print("Role: Student")

# Student1=Student('Rahul',20,'Stu01')
# Student1.show_details()
# Student1.show_student_details()
# Student1.role()