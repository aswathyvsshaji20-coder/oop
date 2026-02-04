# Base Class (Single Inheritance Base)
# class User:
#     def _init_(self, name):
#         self.name = name

#     def login(self):
#         print(f"{self.name} logged in")

# Hierarchical Inheritance (Multiple Children)
# class Student(User):
#     def _init_(self, name, course):
#         super()._init_(name)
#         self.course = course

#     def study(self):
#         print(f"{self.name} is studying {self.course}")

# class Instructor(User):
#     def _init_(self, name, subject):
#         super()._init_(name)
#         self.subject = subject

#     def teach(self):
#         print(f"{self.name} is teaching {self.subject}")

# Multiple Inheritance (Hybrid Part)
# class TeachingAssistant(Student, Instructor):
#     def _init_(self, name, course, subject):
#         Student._init_(self, name, course)
#         Instructor._init_(self, name, subject)

#     def assist(self):
#         print(f"{self.name} is assisting students and instructors")


# ta = TeachingAssistant("Alex", "Python", "Programming")

# ta.login()      # from User
# ta.study()      # from Student
# ta.teach()      # from Instructor
# ta.assist()     # from TeachingAssistant