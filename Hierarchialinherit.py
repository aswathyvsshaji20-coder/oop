
# class Laptop:
#     def __init__(self,intel_core):
#         self.core=intel_core
#     def details(self):
#         print('Laptop intel core is:',self.core)
# class HP(Laptop):
#     def __init__(self, intel_core,RAM):
#         super().__init__(intel_core)
#         self.RAM=RAM
#     def HP_details(self):
#         print("HP lapotop RAM:",self.RAM)

# class Lenovo(Laptop):
#     def __init__(self, intel_core,RAM,OS):
#         super().__init__(intel_core)
#         self.OS=OS

#     def lenovo_details(self):
#         print("Lenovo os is:",self.OS)


# l=HP('i5',234)
# l1=Lenovo('i6',1222,'linux')
# l.details()
# l.HP_details()



# class Employee:
#     def __init__(self,name,emp_id,salary):
#         self.name=name
#         self.emp_id=emp_id
#         self.salary=salary

#     def work(self):
#         print("Employee is working")

#     def get_dertails(self):
#         print(f'Name:{self.name}')
#         print(f'ID:{self.emp_id}')
#         print(f'Salary:{self.salary}')

# class Developer(Employee):
#     def __init__(self, name, emp_id, salary,programing_language):
#         super().__init__(name, emp_id, salary)
#         self.programing=programing_language

#     def work(self):
#         print('Developer is writing code')

#     def show_skill(self):
#         print(f'programing language:{self.programing}')

# class Tester(Employee):
#     def __init__(self, name, emp_id, salary,testing_tool):
#         super().__init__(name, emp_id, salary)
#         self.testing=testing_tool

#     def work(self):
#         print('tester is managing the team')
    
#     def show_tool(self):
#         print(f'Testing Tool:{self.testing}')
    
# class Manager(Employee):
#     def __init__(self, name, emp_id, salary,team_size):
#         super().__init__(name, emp_id, salary)
#         self.team=team_size

#     def  work(self):
#         print('Manger is managing the team')

#     def show_team(self):
#         print(f'Team Size:{self.team}')

# d=Developer('Aswathy',101,5000,'python')   
# t=Tester('Bob',102,60000,'qTest')
# m=Manager('Alice',103,5000,7)
# d.get_dertails  () 
# d.show_skill()
# d.work()

# print()

# t.get_dertails()
# t.show_tool()
# t.work()

# print()
# m.get_dertails()
# m.show_team()
# m.work()