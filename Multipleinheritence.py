
# class Father:
#     pass

# class Mother:
#     pass

# class Child(Father,Mother):
#     pass



# class Dog:
#     def __init__(self,name):
#         self.name=name

#     def dog_details(self):
#         print('Name:',self.name)
       
# class Cat():
#     def __init__(self,food):
#         self.food=food

#     def cat_details(self):
#         print('food:',self.food)
        
# class Animal(Dog,Cat):
#     def __init__(self, name, food,color):
#         Dog.__init__(self,name)
#         Cat.__init__(self,food)
#         self.color=color

# d=Animal('Jacky','catfood','black')
# d.cat_details()
# d.dog_details()
# print(Animal.mro())




# class Electricvehicle:
#     def __init__(self,battery_capacity):
#         self.battery=battery_capacity
#         print('Electricvehicle initialized')

#     def charge(self):
#         print('charging the electric vechicle')
    
#     def start(self):
#         print('Electric vehicle is starting')

# class Autonomoussystem:
#     def __init__(self,sensor_count):
#         self.sensor=sensor_count
#         print('Autonomoussystem is initialized')

#     def self_drive(self):
#         print('Autonomous diving mode activated')

#     def start(self):
#         print("Autonomous system is starting")

# class SmartElectriccar(Electricvehicle,Autonomoussystem):
#     def __init__(self, battery_capacity,sensor_count,brand):
#         Electricvehicle.__init__(self,battery_capacity)
#         Autonomoussystem.__init__(self,sensor_count)
        
#         self.brand=brand
#         print('SmartElectriccar initialized')

#     def start(self):
#         print(f'{self.brand} samrt Electric Car is starting with AI support')
        
        
# c=SmartElectriccar(78,56,'Tesla')
# c.charge()
# c.self_drive()
# c.start()

# print(SmartElectriccar.mro())
