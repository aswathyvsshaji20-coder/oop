# class Bank:
#     bank_name='HDFC'
#     def __init__(self,name,account_number,phone,address,balance=0):
#         self.name=name
#         self._account_number=account_number
#         self.address=address
#         self.phone=phone
#         self.__balance=balance


#     def get_details(self):
#         return f'name:{self.name}\naccount_number :{self._account_number}\naddress:{self.address}\nphone{self.phone}\nbalance{self.__balance}'    

#     def deposit(self,amount):
#         self.__balance += amount
#         print(f'deposit successful {self.__balance}')


#     def withdraw(self,amount): #ammount temporary
#         if amount>self.__balance:
#             print('insufficient balance')
#         else:    
#             self.__balance -=amount
#         print(f'Withdraw successfully{self.__balance}')

     




# class Branch(Bank):
#     def __init__(self, name, account_number, phone, address, balance=0):
#         super().__init__(name, account_number, phone, address, balance)
#     def balance(self):
#         return aa.__balance


# aa=Branch('swathy',123456789,'Bathery',6374456647,5000)
# # print(aa.__balance)
# # print(aa._account_number)
# print(aa.balance()) 




