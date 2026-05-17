#print("hello world!")
'''int->whole numbers
float-> decimal number
str-> text
bool->true/false'''
#age={40:80}
#print(type(age))
'''{} define set 
()tuple
[] list'''

#print(f"hello,{name}!")
'''name=input("your name:")
age=int(input("Enter your age:"))
print(f"{name} will be {age+1} next year")'''
#print(5+3)
#print(5-3)

#print(5*3)

#print(5/2)
#print(5//2)
#print(5%2)
#print(5**2)
#print(5==5)#> greater than sing
##print(10!=7)
#print(5>2)
#print(5<3)
#print(5<=3)
#print(5>=3)
#a=5
#b=10
#print(a <b  & b < 20)
#a=10
#b=5
#result = (a+b) >10 and a!=b 
#print(result)
'''age=int(input("Enter your age:"))
if age>18:
    print("adult")
else:
    print("not adult")'''# eles -if 
#if 
'''age=int(input("Enter your age:"))
if age>=18:
    print("is adult!!!")'''
#elif
'''marks=10
if marks>=90:    
 print("GRADE A") 
elif marks>=75:
 print("GRADE B")
else:
 print("GRADE C")'''
'''age=int(input("Enter your age:"))
country="india"
if age>=18 or country=="india":
    print("Elgible for vote")
    '''
'''logged_in=False
if not logged_in:
    print("please login")'''
# while loop repeats code as long as condition is true.
# useful when nubmer of iteration in umknown 
'''i=10 10,9,8, and so own
while i>=0:
    print(i)
    i-=1'''
'''i=1 1,2,3 and so own
while i<=10:
    print(i)
    i+=1'''
'''while True:
    print(" this will run forever ")'''
'''while True:
    cmd=input("Enter 'exit'to stop:")
    if cmd=='exit':
        break
    '''
#iterates over a sequence (list,string etc)
# more controlled than while
'''for letter in "python":
    print(letter)
for letter in "shameen":
        print(letter)'''
'''for i in range (11):
    print(i)
    i+=1'''
'''for i in range (1,6,2):
    print(i)'''
'''names=["shameen", " alisha","sakshi","pranjal"]
for name in names:
     print(name)'''
'''list=[2,3,4,5]
print(type(list))
a=("2","3","4","5")
print(type(a))
b={"2","3","4"}
print(type(b))'''
# break exit the lop early
# exits the loop immediately
'''for i in range(6):
    if i ==1:
        break 
    print(i)
'''
#continue skip tyhe current iteration
'''for i in range(5):
    if i==2:
         continue
    print(i)'''
# the pass the statement
#. does nothing placeholder
'''for i in range (5):
    if i==3:
        pass 
    print(i)'''
    #break-> exit early(e.g. user input)
    # continue->skip unwanted cases
    # pass-> temporary stub in code
    #nesting (if or loop inside another)
    # used in decision trees grids etc:
'''if user=="admin":
        if password=="123":
             print("access grannted")'''
''' x=10
    if x>5:
         if x<20:
             print("x is between 5 and 20")'''
'''for i in range(3):
 for j in range(3):
  print(i,j)     '''
#multiplication table
#grid-based games
#searching 2d array
'''rows=5
col=5
for i in range(rows):
    for j in range(col):
        print("*", end="")
    print()    '''
# function is a reusable block of code that allow us to structure program in a modular way insted a writing of the same code again  & again we define in a function and we used it whenever it needed
# a reusable block of code
# used to perform a specific task
# imprives code modularity
# TYPES OF FUNCTION 
#built in function (e .g.print() len())
#user define functions
#WHY SE FUNCTION
# a void repetition 
# eaiser to  read and debugg
# enables code reuse
# position vs keyword arguments
#its matter order how you pass 
# explain 1:using positional arguments 
# arguments are matched to parameter based on their position 
'''greet("Alice","hi")#output alice says hi
 # example 2: using keyword arguments
 # arguments are explicity matched to parameter by name
greet(name="bebo",message="hello")#output :bebo says hello
# the order of keyword rguments doesnot matter
greet(message="hello",name="bebo")#output bebo says hello'''
'''def greet(name="shameen"):
    print(f"hello,{name}")
greet()

'''
# def square(x)
#return x*x
# function that returns the square of a number
'''def square(x):
    return x * x'''
#returning multiple value 
# function that returns multiple values as a tuple 
'''def calc(x,y):
returning a tuple containing 
1. the sum of x and y
2.the product of x and y
    return x+y,x*y'''
# FUNCTION ARGUMENTS AND RETURN VALUES
# function can take diffrenet agruments possitional ,keyword and default.
# positional vs keyword argument 
#. positional argument matters how to order pass like greet
# variable scope
# area where a variable is accessible
# types : loacl , global
# variable can be access two major type
# local and global scope 
# local variable exist only inside a function
# global variable exist only inside a function
#local scope
'''def fun(): 
 x=10
 print(x)
fun()
print(x)->Error'''
# global scope
'''x=5
def show():
    print(x)
    show()'''
'''x=5
def change():
    global x 
    x=10'''
#lambda function 
# a function without a name
# one-line expression 
# syntax lambda args: expression( lambda args)
'''add=lambda x,y:x%y
print(add(3,4))#7

'''
# why use lambda
# used with function like map(),filter()
#quicke temporary functionality
'''nums=[1,2,3,4]
even=list(filter(lambda x :x % 2 == 0, nums))'''
# from -improt and more
'''from math import sqrt 
print(sqrt(25))'''
# import with alisa
'''import math as m
print(m.pi)'''
# listing module content
'''import math
print(dir(math))'''
# summary
# import loads the module
# form imports specific object
# as remane for brevity
# dir() show attrbutes/function
# introduction to data architecture
#___________________________________
# what are data structure?
# way of string and organizing data
# python has bulit - in data structure
# built _ in data stucture 
# list
# tuple
# set
# dictinoary
# choosen the write structure
# use list for order collection 
# tuple for fixed data
# set for uniqueness
# dictionary for key value pairs
# list slicing and iteration 
'''nums=[1,2,3,4,5,6]
print(nums[0:7])
print(nums[:-2])'''
'''fruits=["apple","banana","cherry"]
for fruit in fruits:
    print(fruit) '''
'''square=[x ** 3 for x in range(10)]
print(square)'''
# tuple are just like list but immutable once created cannot cbhange 
#  tuple vs list 
#tuple are immutable 
# use when data should  not change 
#  tuple  unpacking 
'''dimension =(1980,1080)
x,y=dimension
print(x)
print(y)'''
'''use cases
coordinates 
database records 
return mmultiple  values '''
''''a=(1,2,3,4,5,6,7)
x,y,z,e,w,r,g=a
print(x)
print(y)
print(z)
print(e)
print(w)
print(r)
print(r)'''
# sets in python 
# stes are unorder  collection that store only unique item
'''colors={"red","blue" "red","orang","yellow","green","borwn"}
print(type(colors))'''
#set operation 
#  union |, intersetion &, difference:-
'''a={1,2,3}
b={2,3,4}
print(a & b)
print(a | b)
print(a - b)
print(b - a)'''
# set are great to removing to duplicate checking membership quickly and perfoming math like operation on groups of data that its of set 
#  dictionary  in python
#  # dictionary  store data in key value pairs
# stores data as key value point
'''student={"name":"shameen","age":20}
print(student["age"])
print(student["name"])'''
# common methods 
# keys(), values(),item(),get(),update()
'''student["age"]=19

for key , value in student.items():
    print(key, value)'''
# nested and mixed data structure 
# list of dictionaies 
'''users=[{"name":"alice"},{"name":"bebo"}]
grades={"maths":[90,85],"science":[99,82]}
profile={"name":"alice","contact":{"email":"a@example.com","phone":"1234"}}

'''
# real-world use
# json-like data
# APIs, web scraping
# config files
# what is OOPs
# A programming paradigm based on "objects"
# objects combine data (attributes) and behaviour (methods)
'''
four pillers of oop
encapsulation 
abstraction
inheritance
polymorphism'''
# class and object
# creating class
'''class person :
    def _int_(self,name):
     self.name
p1=person("shameen")
print(p1.name)'''
# creating object
'''class _int_(self,name):
   self.name= name
   p1 = person("shameen")
   print(p1.name)'''
# class vs object
# class:blueprint
# object:instance of
'''class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name} says woof!")

d = Dog("Max")
d.bark()
'''
# class variable and class methods 
# encapluation 
# bunding data and methods
# access modifiers :pulic pritected(_), private(__)
'''class car:
    def _init_(self):
     self._speed=0
'''
# abstraction 
# hiding internal complexity
# showing only necessary festures
# inheritance in python 
# what is inheritance
# reuse code from a parent class
# subclass inherits properties and methods
# basic example 
'''class Animal :
    def sound(self):
      print("some sound")
class Dog(Animal):
   def bark(self):
      print('woof!')
      Dog().sound()
'''
'''class Animal:
    def sound(self):
        print("some sound")

class Dog(Animal):
    def bark(self):
        print("bark!")
        self.sound()

# Example usage
d = Dog()
d.bark()'''
'''class animal :
 def __init__(self):
   print("This is animal class constructor ")
class dog(animal):
  def __init__(self):
    super().__init__()

dog()'''
'''class Animal:
    def __init__(self):
        print("This is Animal class constructor")

class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("This is Dog class constructor")

# Create an object of Dog
Dog()
'''
# polymorphism : polymorphism is aloww us to  define a single interface but have multiple implementation it speccially uesful 
# same interface,different behaviour 
# function overloading /overriding 
# method overriding example
'''class Bird:
    def speak(self):
        print("tweet")

class parrot(Bird):
    def speak(self):
        print("hello!")  

def animal_sound(animal):      
    animal.speak()

animal_sound(Bird())
animal_sound(parrot())'''
'''class Bird:
    def speak(self):
        print("tweet")

class Parrot(Bird):  # Class names usually start with uppercase
    def speak(self):
        print("hello!")

def animal_sound(animal):  # Missing colon
    animal.speak()

# Function calls
animal_sound(Bird())
animal_sound(Parrot())'''
# reading and writing files in pyhton 
# file handling 
# store data persistently 
# read input form files 
# write logs, reports  user data
'''file= open ("example. txt","r")
content=file.read()
file.close()
print(content)'''
# working with CVS  and JSON
# CSV in ptyhon 
'''import csv
with open("data.csv","r") as f:
    reader=csv.reader(f)
for row in reader:
    print(row)
'''
# exception handling in files operations
#common file errors 
# FileNotFoundError
# IOError
# PermissionError
# numpy basics
'''import numpy as np
arr=np.array[1,2,3]
print(arr)'''
# pandas basics 
# creating pandas 
'''import pandas as pd 
data ={"name":['shameen','alisha'],'age':[19,19]} 
df=pd.DataFrame(data)
print(df)
'''
'''import pandas as pd

# Creating the data dictionary
data = {
    "name": ["shameen", "alisha"],
    "age": [19, 19]
}

# Creating the DataFrame
df = pd.DataFrame(data)

# Displaying the DataFrame
print(df)'''
#install numpy
#pandas
#matplotlib
# matplotlib and data visualization
num=int(input("Enter a number"))
if is_prime(num):
    print("Number is even ")
else:
    print("Numberb is odd")
