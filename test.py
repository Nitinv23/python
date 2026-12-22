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

names = ["Nitin", "Amit", "Rahul","KB"]
ages = [27, 25, 28,29]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")