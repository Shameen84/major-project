                       # function in python :(
                       #-------------------
# block (group)of statement that performs a specific task
# input is know as parameters
# function is used to reduce redundency

'''def calcSum(a,b):
 sum = a + b
 print(sum)
 return sum


calcSum(10 , 20)

calcSum(2 , 4)

calcSum(1 ,9)
'''

'''# function definition 
def calc_sum(a , b):# a , b is called parameter
    return a + b
#sum = calc_sum(10 , 30)

#sum = calc_sum(20 , 40)

sum = calc_sum(40 , 10)# function call(calc_sum); arguments(40 , 10)

print(sum)'''

'''def print_hello():
    print("hello")
  
'''
'''def print_hello():
    print("hello")
print_hello()
print_hello()
print_hello()
print_hello()
print_hello()'''


'''def print_hello():
    print("shameen")
    
print_hello()
    
print_hello()

print_hello()

print_hello()

print_hello()'''

 # optional function like without parameter and return

'''def print_hello():
    print("shameen")
    
like this code it has no given the parameter and return'''


'''def print_hello():
     print("shameen")
output = print_hello()
print(output)'''
# jo function return me kuch return nhi karta uske output me automatically none print karta h


'''def calc_avg(a , b ,c , d):
    sum = a+ b + c
    avg = sum /3
    print(avg)
    return avg
calc_avg(98 , 97 , 95 , 90)'''


# function types :(
#_______________

#1) built_in function
#. print()
#.len()
#.type()
#.range()
#.also define by the those who created it.automatically write


#2) user define function
# means programmer 's write some function according to own uses


'''for i in range(100):
   # print(s)
    #print(type(s))
    #print(len(s))
    print(i)
'''

#default parametr :(
#_________________
# assiging a default value to parameter  , which is used when no argument is passed

#method 1
'''def calc_multi(a = 2 , b = 4):
    print( a *b)
    return a * b
calc_multi( )'''
#method 2
'''def calc_multi(a , b ):
    print( a *b)
    return a * b
calc_multi( 2 , 4 )'''

#method 3 
'''def calc_multi(a, b = 4):
    print( a *b)
    return a * b
calc_multi(  2)'''



#practice question :(

# WAP to print the length of a list.(list is the parameter)

'''cities = ["gonda","lucknow","delhi","chennai","kashmir","gonda","lucknow","delhi","chennai","kashmir"]



def print_len(list):
    print(len(list))

print_len(cities)
   '''


#WAP to print the elements of a list in a single line(list is the parameter)

'''cities = ["gonda","lucknow","delhi","chennai","kashmir","gonda","lucknow","delhi","chennai","kashmir"]

print(cities[0] , end = " ")
print(cities[1] , end = " ")

def print_len(list):
    print(len(list))

print_len(cities)
'''


'''def cal_sum(a , b , c):
    sum = a + b + c
    print(sum )
    return sum
cal_sum(40 , 60 , 100)


cal_sum(2 , 4 , 4)


cal_sum(10, 10 , 10)


cal_sum(6 , 3, 1)
'''
# same code like this:

'''def cal_sum(a , b , c):
    return a + b + c
sum = cal_sum(1 , 2 , 3)

sum = cal_sum(2, 3 , 4)

print(sum)
# short trick :)
'''

'''def print_hello(): #this is a function
    print("hello")

output = print_hello()
print(output)'''

'''def cal_avg(a , b , c):
    sum = a + b + c
    avg = sum/3
    print(avg)
    return avg
cal_avg(99 , 98 , 80)
'''

'''def cal_multi(a = 3 , b = 4):
    print(a * b)
    return a * b
cal_multi()
'''
'''def cal_multi(a  , b = 4):
    print(a * b)
    return a * b
cal_multi(3)
'''

# WAP to print the length of a list(list is the parameter)
'''cities = ["Gonda", "Delhi","Kolkata","Mumbai","Agra"]

print(cities[0] , end="\n")
print(cities[1])
def print_len(list):
    print(len(list))
#print_len(cities)    

def print_list(list):
    for item in list:
        print(item, end="  ")
print_list(cities)'''

#WAP to print the elements of a list in a single line(list is the parameter)

'''cities = ["gonda","lucknow","delhi","chennai","kashmir","gonda","lucknow","delhi","chennai","kashmir"]

print(cities[0] , end = " ")
print(cities[1] , end = " ")

def print_len(list):
    print(len(list))

print_len(cities)'''

# WAP to find the factorial of n (n is the parameter)

'''n = 5
# its a normal way
fact = 1
for  i in range(1, n+1):
    fact *=i
    print(fact)'''
# using def function
'''def cal_fact(n):
    fact = 1
    for i in range (1 , n+1):
        fact *= i
    print(fact)
cal_fact(5)'''

#WAP to convert USD to INR

'''heroes=["ironman","thor","spiderman","Dr.Strange","tony stack"]
def print_list(list):
    print(len(list))

print_list(heroes)
'''

# WAp to convert USD to INR


'''def converter(usd_val):
    inr_val=usd_val*83
    print(usd_val,"USD=",inr_val,"INR")


converter(73)'''


           # Recursion in python 
           #____________________
# when a function calls itself repeatedly.
# loop and recursion is interrelated 
'''def show(m):
    if (m == 0):
        return
    
    print(m)
    show(m - 1)
show(10)'''

'''def show(n):#step 1
    if(n == 0):#step 5 this 
        return #step 2 and this is a as case
    print(n)#step 3
    show(n -1)#step 6
    print("khtm tata by by")
show(5)  #step 4 '''
# stack means layer  one by one :(

'''def fact(n):
    if(n == 1 or n == 0):
        return 1
    return fact(n - 1) * n
print(fact(6))'''

# Write a recursive function to calculate the sum of first n natural number
'''def calc_sum(i):
    if(i == 0):
        return 0
    #print(i)
    return calc_sum(i - 1) + i
sum = calc_sum(5)
print(sum)
'''

# write a recursive function to print all element in a list hint :use list and index as parameter
def print_list(list ,ind = 0):
    if(ind == len (list)):
        return
    print(list[ind])
    print_list(list,ind + 1) 

fruits=["apple","banana","cherry","mango","grapes","orange","watermelon","muskmelon"]

print_list(fruits)




































































