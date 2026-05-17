#del keyword
# used to delete object properties or objects itself
# del s1 .name, del s1
'''class Student :
    def __init__(self,name):
        self.name = name

s1 = Student("shameen")
print(s1.name)
del s1.name
print(s1.name)
'''
# private (like) attributes and methods 
# conceptual implementation in python private attributes and methods are meant to be used only withinh the class and not accessiable from outside the class

class Accounts :
 '''   def __init__(self, acc_no, acc_pass):
        self.acc_no= acc_no
        self.__acc_pass = acc_pass

    def reset_pass(self):
        print(self.__acc_pass)



acc1 = Accounts(123456,"acde")
print(acc1.acc_no)

acc1= Accounts(123456,"acde")
print(acc1.reset_pass())
'''
'''class Person :
    __name = "shameen"


    def __hello(self):
       print("hello person")

    def welcome(self):
          self.__hello()

p1 = Person()

p1.welcome()
'''
'''class Person: chat gpt code
    __name = "shameen"

    def __hello(self):
        print("hello person")

    def welcome(self):
        self.__hello()

p1 = Person()
p1.welcome()  # This will print: hello person
'''
# inheritance when one class(child/derived) derives the properties and methods of another class(parent/base)
# class Car:
#......
# class ToyotaCar(Car):
#.......
#single inheritance

'''(class Car:
    colour = "black"
    @staticmethod
    def start():
       print("car startde...")

       @staticmethod
       def stop():
          print("car stoped....")) yaha se yaha tak pure code ko implement kiya h ToyotaCar(Car)

class ToyotaCar(Car):
   def __init__(self, name):
      self.name = name


car1 = ToyotaCar("foutuner")
car2 = ToyotaCar("pirus")
#print(car1.name)
print(car1.start())
print(car1.colour)
print(car1.name)


print(car2.name)
print(car2.start())
print(car2.colour)'''


# types of inheritance
# single inhritance
# multi-level inheritance
# multiple inheritance


# multi-level inheritance
'''class Car:
    #colour = "black"
    @staticmethod
    def start():
       print("car startde...")

       @staticmethod
       def stop():
          print("car stoped....")

class ToyotaCar(Car):
   def __init__(self, brande):
      self.brande = brande


class Fortuner(ToyotaCar):
   def __init__(self, type):
      self.type = type 


car1=Fortuner("Diesel")
car1.start()
'''
# multiple inheritance
'''class A:
 varA = "welcome to class a"

class B:
 varB = "welcome to class b"


class C(A , B):
  varC = "welcome to class c"

c1 = C()
print(c1.varA)
print(c1.varB)
print(c1.varC)'''

# super methods
# super() methods is used to access methods of the parent class
'''class Car:
    #colour = "black"
    def __init__(self, type):
       self.type = type
       
    @staticmethod
    def start():
       print("car startde...")

       @staticmethod
       def stop():
          print("car stoped....")

class ToyotaCar(Car):# if we call parent class used super()methods
   def __init__(self, name, type):
      super().__init__(type)
      self.brande = name
      super().start()


car1 = ToyotaCar("prius", "electric")
print(car1.type)

'''
# class methods
'''class Person:
    name = "alisha"  # Class variable


    #def changeName(self , name):
       #Person. name = name
     # self.__class__.name = "shameen"

    @classmethod
    def changeName(cls, name):
     cls.name = name # Changes the class variable


p1 = Person()
p1.changeName("shameen")
print(p1.name) # Output: shameen
print(Person.name)''' # Output: shameen

# class methods(cls)
# instance methods(self)
# property : we use @property decorater on any methods in the class to use the methods as a property


'''class Student:
  def __init__(self, phy , chem , maths):
    self.phy = phy
    self.chem = chem
    self.maths = maths
    self.percentage = str((self.phy + self.chem + self.maths)/3)  + "%"

def calculatePercentage(self):
   self.percentage = str((self.phy + self.chem + self.maths)/3)  + "%"


stu1 = Student(99, 90, 78)
print(stu1.percentage)


stu1.phy = 86
print(stu1.phy)   
stu1.calculatePercentage() 
print(stu1.percentage)'''
 
'''class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
        self.percentage = str((self.phy + self.chem + self.maths) / 3) + "%"

    def calculatePercentage(self):
        self.percentage = str((self.phy + self.chem + self.maths) / 3) + "%"

# Creating object
stu1 = Student(99, 90, 78)
print(stu1.percentage)   # Output: 89.0%

# Updating marks
stu1.phy = 86
print(stu1.phy)          # Output: 86

# Recalculating percentage
stu1.calculatePercentage()
print(stu1.percentage)   # Output: 84.67%
'''



'''class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
        #self.percentage = str((self.phy + self.chem + self.maths) / 3) + "%"
@property
def percentage(self):
      return str((self.phy + self.chem + self.maths) / 3) + "%"
# Creating object
stu1 = Student(99, 90, 78)
print(stu1.percentage)   # Output: 89.0%

# Updating marks
stu1.phy = 86
print(stu1.percentage)   

'''

'''class Student:
    def __init__(self, phy, chem, maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.maths) / 3) + "%"

# Creating object
stu1 = Student(99, 90, 78)
print(stu1.percentage)   # Output: 89.0%

# Updating marks
stu1.phy = 86
print(stu1.percentage)   # Output: 84.67%
'''


#polymorphism: operating overloading when the same operator is allowed to have meaning according to the context
# operators and dunder function
# a + b = a__add__(b) addition 
# a - b = a__sub__(b) substraction
# a * b = a__mul__(b) multiple
# a / b = a__truediv__(b)division 
# a % b = a__mod__(b) addition


#operator overloading
'''print(1 + 2) #3
print(type(1))
print("shameen " + "sabir") # concatenate
print(type("apna"))
print([1 , 2 , 3]+[4 , 5 ,6]) # merge
print(type([1 , 2 , 3]))'''
# there are different type of use (+) plus in the code and here are different meaning 
# normal(real)  number : 1,2,3,4,-5
# complex numbar = 1i + 3j = i: real , j: imagneary number first is always real no. and second is complex no.
# 1i + 3j
# 2i + 5j = 3i + 8j


'''class Complex:
 def __init__(self, real, img):
   self.real = real
   self.img = img

def showNumber(self):
    print(self.real, " i +", self.img,"j")


num1 = Complex(1 , 3)
num1.showNumber()'''


'''class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

num1 = Complex(1, 3)
num1.showNumber()  # Output: 1 i + 3 j


num1 = Complex(4 , 6)
num1.showNumber()

num1 = Complex(10 , 20)
num1.showNumber()

'''
'''class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

def add(self, num2):
   newReal = self.real + num2.real
   newImg = self.img + num2.img
   return Complex(newReal, newImg)

   
num1 = Complex(1, 3)
num1.showNumber()  # Output: 1 i + 3 j


num1 = Complex(4 , 6)
num1.showNumber()

num3 = num1.add(num2)
num3.showNumber()
'''
'''class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    

    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)
    def __mul__(self, num2):
        newReal = self.real * num2.real
        newImg = self.img * num2.img
        return Complex(newReal, newImg)



# Creating objects
num1 = Complex(1, 3)
num1.showNumber()  # Output: 1 i + 3 j

num2 = Complex(4, 6)
num2.showNumber()  # Output: 4 i + 6 j

# Adding complex numbers
#num3 = num1.add(num2)
num3 = num1 * num2
num3.showNumber()  '''# Output: 5 i + 9 j
 
'''class Cricle:
   def __init__(self , radius):
    self.radius = radius 

   def area(self):
      return (22/7) * self.radius ** 2
  
   def perimeter(self):
      return 2 * (22/7) * self.radius

   
c1 = Cricle(21)
print(c1.area())
print(c1.perimeter())

'''
'''class Employee:
   def __init__(self, role, dept, salary):
     self.role = role
     self.dept = dept
     self.salary = salary
   def showDetails(self):
       
      print("role =",self.role)
      print("dept =", self.dept)
      print("salary = ", self.salary)
class Enginneer(Employee):
  def __init__(self, name, age):
    self.name = name 
    self.age = age
    super().__init__("Engineer", "IT","75,000")



#e1=Employee("accountent","Finance","60,000")
#e1.showDetails()


engg1= Enginneer("Elon Musk", 40)
engg1.showDetails()

'''

'''class Order:
      def __init__(self, item, price):
          self.item = item
          self.price = price

      def __gt__(self,ord2):
                   return self.price > ord2.price

ord1 = Order("chips", 20)
ord2 =Order("tea",15)
print(ord1 > ord2)
'''

















































































































































































































































































































