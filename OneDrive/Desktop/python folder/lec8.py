#OOPs in python
# to map with real world scenarios , we started using object in code
# this is called object oriented programming.
'''a = 10
b = 20
sum = a + b
print(sum)'''

#obect like pencil, pen etc
#if you create a object before you create object's calss
# class  and object
# class is a blue print for creating objects.
# student is a object name , add, cont, etc is a student class
'''class Student:
    name ="shameen"
s1=Student()
print(s1.name)

s2 = Student()
print(s2.name)'''
'''class Car:
    name = "BMW"
    colour = "black"
    model =" model-84"
c1 = Car()    
print(c1.colour)
print(c1.name)
print(c1.model)
print(c1.colour)'''
'''class Pen:
    name = "cello"
    colour ="black"
    pen_colour ="blue"
    pen_type ="gel"
    
p1 = Pen()
print(p1.name)
print(p1.colour)
print(p1.pen_type)
print(p1.pen_colour)
print("These all thing together build a pen..")'''

#__init__ function (it is called constructor)
# all classes have a function called __init__() which is always executed when the class is beung initiated
# if we dont write a __init__() function python has automatically created and executed 
# data , variables are called attributes

#parametrized constructor
'''class Student:
    
    def __init__(self,name,marks,age):#self has been worked for te constructor like s1 = Student()
        self.name= name
        self.marks=marks
        self.age=age
      #  print(self)
        print("Adding new student in database...")
    
s1 = Student("shameen",100,19)#yaha se jo bhi ham ko print karana hoge usko__init__() function me likhana hoga
print(s1.name)
print(s1.marks)
print(s1.age)

s2= Student("Alisha",90,19)
print(s2.name)
print(s2.marks)
print(s2.age)


s3 = Student("sakshi",80,19)
print(s3.name)
print(s3.marks)
print(s3.age)


s4= Student("pranjal",70,19)
print(s4.name)
print(s4.marks)
print(s4.age)'''


#simple pro.without using constructor

'''class Student:
    name="shameen"
s1 = Student()
print(s1.name)

s1 = Student()
print(s1.name)


s1 = Student()
print(s1.name)


s1 = Student()
print(s1.name)
'''
#defalut constructor
'''def __init__(self):
    pass'''
 
# class and intance attributes
#class.attr
#obj.attr
# if you write common code of line in OOPs using college_name="-------"
# same name h agar class me or object me to object vali ki reference jada hogi
# methods : methods are function that belong to object.
# class is a collection of two things data(attributes) and metods

'''class Student :
    college_name="MSITM College"
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
     #   self.age= age


    def welcome(self):
        print("welcome student,",self.name)

    def get_marks(self):
            return self.marks
        
   # def get_age():
    #    return self.age
    

s1 = Student("shameen",100)
s1.welcome()
print(s1.get_marks())  
#print(s1.get_age())      

s2 = Student("alisha", 90)
s2 . welcome()
print(s2.get_marks())


s3 = Student("pranjal", 80)
s3. welcome()
print(s3.get_marks())

'''

# create student class that takes name and marks of 3 subject as a arguments in constructor . then create a method to print the average

'''class Student:
    def __init__(self,name,marks):
        self.name = name
        self. marks= marks

        @staticmethod # decorater
    def hello():
    print("hello")


    def get_avg(self):
        sum = 0
        for vlu in self.marks:
            sum+=vlu
            print("hello", self.name,"your average is...",sum/3)

s1=Student("shameen", [98,99,100])
s1.get_avg()       
s1.name="ssssss"
s1.get_avg()


s2=Student("alisha",[88,66,77])
s2.get_avg()
print("here is the work is compeleted")
'''

# static method :method that dont use the self parameter(work at class level)

'''
def __init__(---------)
-------------------
-------------------
----------------
@staticmethod------------
-------------
-----------------------
--------------------
-----------------------
--------------------'''
#using @staticmethod
'''class Student():
    def __init__(self,name):
        self.name= name

    @staticmethod
    def hello():
            print("hello")


s1= Student("shameen")
print(s1.name)
s1.hello()
'''
#important
#abstraction: hiding the implementation details of a class and only showing the essential features to the user 
# encapsulation :wrappinh data and function into a single unit (object).
#abstraction code in python

'''class Car:
    def __init__(self):
        self.acceleater = False 
        self.bkr= False
        self.clucth = False

    def start(self):
        self.clucth = True
        self.acceleater=True
        print("car started...")


c1=Car()
c1.start() '''
 # encapsulation code in python(data + function)

# create accounts class with 2 attributes - balance and account no. create methods for debit ,credit and printing the balance

'''class Accounts:
    def __init__(self, balance, accounts):
        self.balance= balance
        self. accounts= accounts


#debit
def debit(self,amount):
    self.balance -= amount
    print("Rs.",amount,"was debited")

#cretid
def credit(self,amount):
    self.balance += amount
    print("Rs.",amount,"was credit")


def get_balance(self):
        return self.balance


accounts1 = Accounts(10000,25800)
accounts1.debit(1000)
accounts1.credit(500)'''





class Accounts:
    def __init__(self, balance):
        self.balance = balance

    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "debited")

    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "credited")

    def get_balance(self):
        return self.balance

# Create account
acc1 = Accounts(10000)

# Transactions
acc1.debit(1000)
acc1.credit(500)

# Show balance
print("Final Balance:", acc1.get_balance())



































































































