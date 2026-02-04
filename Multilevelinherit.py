# class Grandparent:
#     pass
# class Parent(Grandparent):
#     def __init__(self,name,div):
#         self.name=name
#         self.div=div

#     def detail(self):
#         print(f'name:{self.name}\ndiv:{self.div}')

# class Child(Parent):
#     def hello(self):
#         print("helloooo")  

# class Grandchild(Child):
#     pass

# Aswathy=Grandchild('ammu','d')
# print(Aswathy.hello())





# class Manager:
#     def __init__(self,company_id,company_name):
#         self.company_id=company_id
#         self.company_name=company_name

#     def details(self):
#         print(self.company_id,self.company_name)
    
#     def role(self):
#         print("Role :Manager")

# class HR(Manager):
#     def __init__(self, company_id, company_name,HR_id):
#         super().__init__(company_id, company_name)
#         self.HR_id=HR_id

#     def show_details(self):
#         print(self.HR_id)

#     def role(self):
#         print("Role: HR")
        

# class Employee(HR):
#     def __init__(self, company_id, company_name, HR_id,Employee_id):
#         super().__init__(company_id, company_name, HR_id)
#         self.Employee_id= Employee_id

#     def employee_details(self):
#         print('Company_id :',self.company_id)
#         print('Company_name :',self.company_name)
#         print('HR_id :',self.HR_id)
#         print('Employee_id :',self.Employee_id)
    
#     def role(self):
#         # print("Role:Employee")
#         super().role()

# c=Employee(12345,'Microsoft',34567,9877)
# c.employee_details()
# c.role()


 
# class Animal:
#     def __init__(self,food):
#         self.food=food
#         print("Animal constructor called")

#     def eat(self):
#         print("Animal eats",self.food)

#     def type(self):
#         print("Type:Animal")

# class Pet(Animal):
#     def __init__(self, food,name):
#         super().__init__(food)
#         self.name=name
#         print('Pet constructor called')

#     def play(self):
#         print(self.name,'likes to play')

#     def type(self):
#         print("Type:Animal")

# class Cat(Pet):
#     def __init__(self, food, name,color):
#         super().__init__(food, name)
#         self.color=color
#         print("Cat constructor called")

#     def sound(self):
#         print('cat says meow')

#     def type(self):
#         print("Type:Animal")
        

# c=Cat("Fish",'Kitty','White')
# c.eat()
# c.play()
# c.sound()
# c.type()
           

# #Accessing Variable from Parent Classes
# print('Food',c.eat)
# print("Name",c.name)
# print("Name",c.color)

# #Checking Object Relationship
# print(isinstance(c,Cat))
# print(isinstance(c,Pet))
# print(isinstance(c,Animal))
