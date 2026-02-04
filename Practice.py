# class Person:

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# p1=Person('Achu',23)
# print(p1.name)
# print(p1.age)
        



# class Student:

#     def __init__(self,name,mark):
#         self.name=name
#         self.mark=mark

# Aswathy=Student('Aswathy',35)
# print(Aswathy.name)
# print(Aswathy.mark)




# class Employee:
#     company = "TCS"   # class variable

#     def __init__(self, name):
#         self.name = name  # instance variable

# e1 = Employee("Rahul")
# e2 = Employee("Anu")

# # print(e1.name)
# Employee.company = "Infosys"

# print(e1.company)  # Infosys
# print(e2.company)  # Infosys



# class Student:
#     count=0
#     def __init__(self,name,age,place):
#         self.name=name
#         self.age=age
#         self.place=place
#         Student.count=Student.count+1

# Aswathy=Student('Achu',21,'bathery')
# Aswathy=Student('Achu',21,'bathery')
# Aswathy=Student('Achu',21,'bathery')
# Aswathy=Student('Achu',21,'bathery')
# print(Aswathy.name)
# print(Aswathy.age)
# print(Aswathy.place)
# print(f'{Aswathy.name}\n{Aswathy.age}\n{Aswathy.place}')
# print(Student.count)
        



# class Hospital:
#     Hospital_name='Vinayaga'
#     def __init__(self,patient_name,age,place):
#         self.patient_name=patient_name
#         self.age=age
#         self.place=place

# Aswathy=Hospital('Aswathy',21,'Bathery')
# print(f'{Aswathy.patient_name}\n{Aswathy.age}\n{Aswathy.place}') 


# print(Aswathy.Hospital_name)

# Hospital.Hospital_name='Assumption'   #class variable change
# print(Aswathy.Hospital_name)        

# Aswathy.place='Ambalamoola'
# print(f'{Aswathy.place}')             #instance variable change



# # Aswathy=Hospital('Aswathy',21,'Bathery')
# # del Aswathy.age
# # print(Aswathy.age)


# del Hospital.Hospital_name
# print(Hospital.Hospital_name)
# from Encapsule import Bank
# Aswathy=Bank('Aswathy',123456789,'Bathery',6374456647,5000)