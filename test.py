# print("hello");
# age = 2;
# print(age);

# if age>=18:
#   print(True);
# else: 
#   print(False);

#  # python is dynamically typed
# value = 100
# print(value)

# value = "Hello Python"
# print(value)

# number = 2+3j;

# print(number);

##Data set in python
# skills = ["Node.js", "AWS", "Python","AWS"] #list
# print(skills);

# coordinates = (10,20,30,10,20,30) #tuple
# print(coordinates);

# unique_number = {1,2,2,1,3,4,5} #set
# print(unique_number) # it will only print the unique number as it is set data set.

# skills.append("S3"); #appending in the list 
# print(skills);

# unique_number.add(10);

# print(unique_number); #appending in the set.

# dictionary = {
#   "name" : 'test',
#   "age":"20",
#   "profession":"reel"
# }

# print(dictionary);

# print(dictionary['name']);
# del dictionary['name'];
# print(dictionary);


#types in python

# name = "Nitin"
# age = 27
# salary = 25000.5
# is_active = True

# print(type(name))
# print(type(age))
# print(type(salary))
# print(type(is_active))

# age = "27"

# print(type(age))

# age = int(age)

# print(type(age))

#type conversion and f in printing
# price = "499"

# price = int(price)

# print(price + 100)

# print(f"price : {price}");


# age = 5; city = "Jaipur"
# if age>10 and city == "Jodhpur":
#   print("b&b in jodhpur");
# elif age>20 and city == "Jaipur":
#   print(f"raised in Jaipur = {age}");
# else :
#   print("Default Error");


# cities = ["Jaipur","Jodhpur","Pali","Ajmer"];

# for x in cities:
#   print(x);

# print ("Bengaluru" in cities);
# print ("Mumbai" not in cities);

# print("Jodhpur" in cities);
# print("Jaipur" not in cities);



# important topic
# a = [1,2,3];
# b = a;
# c = [1,2,3];

# print(a==c); 
# print (a is b);
# print (c is a);
# print(b is a);

# name = input("enter your name");
# print(name);

# a = input("enter 1st number");
# b= input ("enter 2nd number");

#print(int(a)+int(b)); # this is one method


# a = int(input("enter 1st number"));
# b= int(input ("enter 2nd number"));

# print(a+b);


# print('----------Welcome to calculator----------');
# a = int(input("enter 1st number"));
# b = int(input("enter 2nd number"));

# operator = (input("Enter the operator from +,-,*,/"));

# if(operator=="+"):
#   print(f"your output is {a+b}");
# elif(operator=="-"):
#   print(f"your output is {a-b}");
# elif(operator=="*"):
#   print(f"your output is {a*b}");
# elif(operator=="/"):
#   print(f"your output is {a/b}");
# else:
#   print("Enter the correct operator");

# age = 25;
# res = "Adult" if age>=18 else "Minor";
# print (res);

# for x in range(1,6):
#   print(x);


# for x in range(2,20,2):
#   print (x);
# for x in range(20,2,-1):
#   print(x);

# cities = ["Jaipur", "Jodhpur", "Pali", "Ajmer"]

# for index, city in enumerate(cities):
#     print(index, city)

#zip mathod
# names = ["Nitin", "Amit", "Rahul","KB"]
# ages = [27, 25, 28,29]

# for name, age in zip(names, ages):
#     print(f"{name} is {age} years old")

# numbers = [10, 20, 30, 40, 50, 60]

# print(numbers[1:6:2])
# print(numbers[::-1])

# numbers.insert(1,90)
# print(numbers)


users = ["Nitin", "Rahul", "Amit", "Priya","Nitin", "Rahul", "Amit", "Priya"]

# users.remove("Rahul")  # Removes by value
# print(users)

# users.pop()            # Removes last element
# print(users)

# users.pop(0)           # Removes element at index 0
# print(users)

# del users[0]           # Deletes element at index 0
# print(users)


# unique_users = set(users);

# print(unique_users);

# print(type(unique_users));

# users = dict()

# users["name"] = "Nitin"
# users["name2"] = "Rahul"

# print(users)

# numbers = set([1,2,1,1,2,2,2]);
# numbers.add(3);
# numbers.add(3)
# print(numbers);

# skills = {"Python", "JavaScript","Python"} # it is set

# skills.add("FastAPI")

# # print(skills);

# skills.discard("Java");
# # skills.remove("Java"); # error as no java present
# print(skills);


# backend = {"Python", "Node.js", "AWS"}
# ai = {"Python", "LLM", "RAG"}
# print(backend | ai) # common element of both the sets.
# print(backend & ai) # intersection of both the set


# print(backend - ai) # different element - Elements present in the first set but not the second.


#dictionary

# user = {
#     "id": 101,
#     "name": "Nitin",
#     "role": "Software Engineer"
# }

# print(user["name"])
# print(user["role"])

# # print(user["email"])        # KeyError
# print(user.get("email"))    # None
# print(user.get("email", "Not Available"))

# user = {
#     "id": 101,
#     "name": "Nitin"
# }

# # Add
# user["email"] = "nitin@example.com"

# # Update
# user["name"] = "Nitin Vyas"

# print(user)

# user.update({
#     "role": "Backend Engineer",
#     "experience": 3,
#     "name":"ttt"
# })
# print(user)

# user.pop("role");

# print(user.keys())
# print(user.values())
# print(f"items {user.items()}")

# print(user);

# del user["name"]  # Delete a specific key

# print(user)
# # user.clear()
# print(user)


# for key in user:
#     print(key)


# for key, value in user.items():
#     print(key, ":", value)    

# users = [
#     {
#         "id": 1,
#         "name": "Nitin",
#         "skills": ["Node.js", "AWS"]
#     },
#     {
#         "id": 2,
#         "name": "Rahul",
#         "skills": ["Python", "FastAPI"]
#     }
# ]

# print(users[0]["name"])
# print(users[1]["skills"])    

# users = {
#     1: {
#         "name": "Nitin",
#         "skills": {"Node.js", "AWS"}
#     },
#     2: {
#         "name": "Rahul",
#         "skills": {"Python", "FastAPI"}
#     }
# }

# # Add a new skill
# users[1]["skills"].add("Python")
# print(users.items())
# # Display all users
# for user_id, user_data in users.items():
#     print("User ID:", user_id)
#     print("Name:", user_data["name"])
#     print("Skills:", user_data["skills"])
#     print("------------------")

# # Find users who know AWS
# for user_id, user_data in users.items():
#     if "AWS" in user_data["skills"]:
#         print(user_data["name"], "knows Python")


# def add(a,b=10):
#   print(f"parameters = {a}, {b}")
#   print(a+b);
#   return a+b;

# print(f"returned value = {add(5,4)}")
# add(10,20)

# add(20)

# add(b=40,a=90)



# def calc(*num):
#   print(sum(num));

# calc(5,8,9,2);

# def calculate_sum(*numbers):
#     print(numbers)
#     return sum(numbers)

# print(calculate_sum(10, 20))
# print(calculate_sum(10, 20, 30, 40))

# def create_user(**details):
#     print(details)

# create_user(
#     name="Nitin",
#     age=28,
#     role="Backend Engineer"
# )


# count = 10

# def update():
#     global count
#     count = 20

# update()

# print(count)

# add = lambda a, b: a + b

# print(add(10, 20))


# square = lambda number : number*number
# print(square(510));

# users = [
#     {"name": "Nitin", "age": 28},
#     {"name": "Rahul", "age": 25},
#     {"name": "Amit", "age": 30}
# ]

# users.sort(key=lambda user: user["name"])

# print(users)


# def greet():
#   return "hello"

# def execFunc(func):
#   return func

# print(execFunc(greet()));


#  map method and other also

# numbers = [1,2,3,4,5]

# def square(num):
#   return num*num

# res = []
# res = map(square,numbers);
# print(list(res))


# res = map(lambda num : num*num , numbers);

# print(list(res));

# numbers = [5,3,1,2,3,4,5,7,8,8,9]
 
# print(list(filter (lambda num : num>5,numbers)))


# closure
# def counter():
#     count = 0

#     def increment():
#         nonlocal count
#         count += 1
#         return count

#     return increment


# my_counter = counter()

# print(my_counter())
# print(my_counter())
# print(my_counter())

# decorators

# def my_decorates(func):
#   def wrapper():
#     print("Start")
#     func()
#     print("End")
#   return wrapper;

# @my_decorates
# def greet():
#   print("Running....")


# greet()


# def decorator1(func):
#     def wrapper():
#         result = func()
#         return result + 10
#     return wrapper


# def decorator2(func):
#     def wrapper():
#         result = func()
#         return result * 2
#     return wrapper


# @decorator1
# @decorator2
# def calculate():
#     return 5


# print(calculate())

# description = """
# I am a backend developer.
# I am learning Python.
# My goal is to become an Applied AI Engineer.
# """

# print(description)

# name = "Nitin"
# age = 28

# print("My name is {} and I am {} years old.".format(name, age))

# name = "Nitin"

# print("Hello %s" % name)

# price = 499.567

# print(f"Price: ₹{price:.2f}")


# def register_user(age):

#     if age < 18:
#         raise ValueError("Age must be 18 or above")

#     return "Registration successful"


# print(register_user(2))


# class AIServiceError(Exception):
#     pass


# def call_ai_service(prompt):

#     if not prompt:
#         raise AIServiceError("Prompt cannot be empty")

#     return "AI response"


# try:
#     response = call_ai_service("")
#     print(response)

# except AIServiceError as error:
#     print("AI service failed:", error)

# try:
#     number = int("hello")
#     print(number)

# except ValueError:
#     print("Invalid value")

# finally:
#     print("Completed")    


# file = open("users.txt", "w")

# file.write("Nitin\n")
# file.write("Rahul\n")
# file.write("Amit\n")

# file.close()


# file = open("users.txt","r");
# print(file.readlines());
# print(file.readlines())

# users = ["Nitin", "Rahul", "Amit","Suresh"]

# file = open("users.txt", "w")

# file.writelines(user + "\n" for user in users)

# file.close()

# with open("users.txt", "r") as file:
#     content = file.read()
#     print(content)

# import json

# user = {
#     "id": 101,
#     "name": "Nitin",
#     "role": "Backend Developer",
#     "skills": ["Python", "Node.js", "AWS"]
# }
# print(json.dumps(user));

# with open("user.json", "w") as file:
#     json.dump(user, file, indent=4)


# with open("user.json", "r") as file:
#     user = json.load(file)

# print(user["name"])
# print(user["skills"])

#   json.dump()	Python object → JSON file
# json.load()	JSON file → Python object
# json.dumps()	Python object → JSON string
# json.loads()	JSON string → Python object

# from math import sqrt

# print(sqrt(25))

# from math import sqrt, factorial

# print(sqrt(49))
# print(factorial(5))

# import random

# print(random.randint(1,100))


# from datetime import datetime

# current_time = datetime.now()

# print(current_time)



# class User :
#   company = "XYZ"
#   def __init__(self,name,age):
#     self.name = name
#     self.age = age

#   def changeName(self,name,age):
#     self.name = name;
#     self.age = age

#   def general(self):
#     print(f"general method = {self.age}")  

# user1 = User("A",10);
# user2 = User("B",20);

# print(user1.name)
# print(user2.age);
# print(user2.name);


# user1.changeName("C",30);
# print(user1.age)

# print(user1.general())

# print(user1.company)
# print(user2.company)




# class Employee:
#   company = "BBB"
#   @classmethod
#   def change_company(cls,new_company):
#     cls.company = new_company

# print(Employee.company)
# Employee.change_company("VVVV");
# print(Employee.company)


# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"User:{self.name} , age : {self.age}"    

# user = User("Nitin", 28)

# print(user)

# class Calculator:
#     @staticmethod
#     def add(a, b):
#         return a + b

# print(Calculator.add(10, 20))

# class Counter:
#     count = 0

#     def __init__(self, name):
#         self.name = name
#         Counter.count += 1

#     def show(self):
#         print(self.name, Counter.count)


# a = Counter("A")
# b = Counter("B")

# a.show()
# b.show()



# inheritance


# class Employee :
#   def __init__(self,name,salary,department):
#     self.name = name
#     self.salary = salary
#     self.department = department

#   def display_details(self):
#     print(f"name = {self.name}, salary = {self.salary}, department = {self.department}")  

# class Developer(Employee):
#   def __init__(self, name, salary, department,age):
#     super().__init__(name, salary, department)
#     self.age = age;

#   def display_all_data(self):
#     super().display_details()
#     print(f"age is ={self.age}")


# developer1 =Developer("A",1000,"IT",25)

# developer1.display_details()
# developer1.display_all_data()


# # multilevel inheritance

# class Animal:
#     def eat(self):
#         print("Eating")


# class Mammal(Animal):
#     def walk(self):
#         print("Walking")


# class Dog(Mammal):
#     def bark(self):
#         print("Barking")


# dog = Dog()

# dog.eat()
# dog.walk()
# dog.bark()


# class Camera:
#     def take_photo(self):
#         print("Taking photo")


# class Phone:
#     def make_call(self):
#         print("Making call")


# class SmartPhone(Camera, Phone):
#     def make_call(self):
#        print("Calling method of smartPhone")
       


# mobile = SmartPhone()

# mobile.take_photo()
# mobile.make_call()

# # polymorphism
# class Razorpay:
#     def pay(self, amount):
#         print(f"Paid {amount} using Razorpay")


# class Stripe:
#     def pay(self, amount):
#         print(f"Paid {amount} using Stripe")


# class PayPal:
#     def pay(self, amount):
#         print(f"Paid {amount} using PayPal")


# def process_payment(payment_gateway, amount):
#     payment_gateway.pay(amount)


# process_payment(Razorpay(), 1000)
# process_payment(Stripe(), 2000)
# process_payment(PayPal(), 3000)


# # duck typing

# class PDF:
#     def read(self):
#         print("Reading PDF")


# class WordDocument:
#     def read(self):
#         print("Reading Word document")


# class TextFile:
#     def read(self):
#         print("Reading text file")


# def process_document(document):
#     document.read()


# process_document(PDF())
# process_document(WordDocument())
# process_document(TextFile())


# class Notification:
#     def send(self, message):
#         raise NotImplementedError("Child class must implement send()")


# class EmailNotification(Notification):
#     def send(self, message):
#         print(f"Sending email: {message}")


# class SMSNotification(Notification):
#     def send(self, message):
#         print(f"Sending SMS: {message}")


# class WhatsAppNotification(Notification):
#     def send(self, message):
#         print(f"Sending WhatsApp message: {message}")


# def notify_user(notification, message):
#     notification.send(message)


# email = EmailNotification()
# sms = SMSNotification()
# whatsapp = WhatsAppNotification()

# notify_user(email, "Your order is confirmed")
# notify_user(sms, "Your OTP is 1234")
# notify_user(whatsapp, "Your delivery is on the way")


# numbers = [10, 20, 30, 40]

# iterator = iter(numbers)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


# numbers = [10, 20]

# iterator = iter(numbers)
 
# while True:
#   try:
#      print(next(iterator))
#   except StopIteration:
#      print("Error of stop iteration")  
    
# class NumberIterator : 
#   def __init__(self,limit):
#     self.limit = limit
#     self.current = 1

#   def __iter__(self):
#     return  self

#   def __next__(self):
#     if self.current <= self.limit:
#       value = self.current
#       self.current += 1
#       return value

#     raise StopIteration


# numbers = NumberIterator(5);

# for number in numbers:
#   print(number)
  
# def generate_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5


# numbers = generate_numbers()

# print(next(numbers))
# print(next(numbers))
# print(next(numbers))


import sys

# list_data = [x for x in range(100_000)]
# generator_data = (x for x in range(100_000))

# print(sys.getsizeof(list_data))
# print(sys.getsizeof(generator_data))    


# # List comprehension
# numbers_list = [x * 2 for x in range(5)]

# # Generator expression
# numbers_generator = (x * 2 for x in range(5))

# print(numbers_list)
# print(numbers_generator)


# print(next(numbers_generator))

# print("Here")
# for num in numbers_generator:
#   print(num)

# print (list(numbers_generator))


# def generate_numbers():
#     for x in range(5):
#         yield x * 2

# numbers = generate_numbers()

# print(sys.getsizeof(numbers))
# print(numbers)

# print(next(numbers))
# print(next(numbers))

import asyncio


async def generate_data():
    for number in range(3):
        print("here")
        await asyncio.sleep(1)
        yield number


async def main():
    async for item in generate_data():
        print(item)


asyncio.run(main())

# def read_large_data():
#     for num in range(1, 1_000_001):
#         if num % 5 == 0:
#             yield num


# # # Access generator
# # numbers = read_large_data()

# # for num in numbers:
# #     print(num)