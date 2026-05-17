#loops in python
#loops are used to repeat instruction


'''count = 1
while count <= 5:
    print("hello")
    count = count+1
print(count)
'''
'''i = 1
while i <=100:
    print("shameen",i)
    i =i +1
print(i)
'''

'''i =1
while i<=5:
    print("Shameen")
    i = i+1    
print("Here is the loops ended")'''

'''i =5
while i>=1:
    print(i)
    i = i-1    
print("Here is the loops ended")
'''

'''
i =5
while i < 6:
    print(i)
    i = i-1    
print("Here is the loops ended")
'''
#print a number from 1 to 100
'''i = 1
while i<= 100:
        print(i)
        i = i+1
print("loops are ended")'''


'''i = 100
while i>= 1:
        print(i)
        i = i-1
print("loops are ended")'''

# print the multiple table of a number n
'''n = int(input("Enter the number ->"))
i = 1
while i<= 10:
    print(n*i)
    i +=1

'''

# print the element of the following list using a loop
  
#num =[1,4,9,16,25,36,49,64,81,100]
'''print(num[0])
print(num[1])
print(num[2])'''

'''idx=0
while idx < len(num):
    print(num[idx])
    idx =idx +1
   '''


#search for a num x in this tuple using loop

'''num =(1,4,9,16,25,36,49,64,81,100)

x = 49

i = 0
while i< len(num):
       if(num [i] == x):
           print("found at idx ",i)
       else:
            
            print("finding here....!!!!!")
       i+=1'''


# break and continue
#-------------------
#break-> used to terminate the loop when encountered.

#continue-> terminates execution in the current iteration and continues of the loop with the next iterayion


#num =(1,4,9,16,25,36,49,64,81,100)
# break code
'''i = 1
while i<=5:
    print(i)
    if(i == 3):
        break
    i+=1
print("end of loop") 
'''
''''
num =(1,4,9,16,25,36,49,64,81,100)

x = 36

i = 0
while i< len(num):
       if(num [i] == x):
           print("found",i)
           break
       else:
            print("finding...!!!")
       i+=1

print("end of loop")

'''
#continue :
#---------
'''i =0
while i<= 5:
   # print(i)
    if(i%2 == 1):
        i +=1
        continue
    print(i)
    i +=1'''

# loops in python (for loop) loops are used for sequential travesal for traversling list ,string, tuples etc

'''list = ["brinjal","chilli","onion","potato","tomato"]
    

for i in list:
    print(i)
'''
'''tup = (1,2,3,4,5,6)
for i in tup:
    print(i)

'''
'''range = "shameen"
for i in range:
    print(i)
'''
'''fir = "shameen"
for i in fir:
    print(i)'''



'''u = "shameen"
for x in u:
    if( x == 'a'):
         print("a found")
         break
    print(x)
else:
      print("end")  

'''


'''str = "apnacollege"

for char in str:
    if(char =="o"):
        print("O found ")
        break
    print(char)
else:
    print("end")    
'''


# print the element of the following list using a loop


'''nums = [1,4,9,16,25,36,49,64,81,100]

for i in nums:
    print(i)'''

# search for a number x in this  tuple using loop:
'''nums =(1,4,9,16,36,25,36,49,64,81,100,49)
x=49
idx=0

for i in nums:
    if(i ==  x):

        print("number found as idx ->:",i)
        break
    idx+=1'''
# range()
# range function returns a sequence of numbers ,starting from 0 by default and increments by 1(by default), and stops before a specified number.
# range (start? , stop,step ?)


'''for i in range(6):
    print(i)

'''
'''#list=[1,2,1]
list =[1,2,3]
copy_list=list.copy ()
copy_list.reverse()
if (copy_list == list):
    print("palindrom")
else:
    print("not palindrom")    
'''
'''for i in range(10):#stoping
    print(i)'''

'''for i in range(-10,11):#starting , stoping
    print(i)'''
#step size means kitne nymbers se increase karana h
'''for i in range(2,100,2):# stop, start,step
    print(i)

'''

# using for and range

#print numbers from 1 to 100

'''for i in range(100):
    print(i)
'''

#print numbers from 100 to 1


'''for i in range(100,0,-1):
    print(i)

'''

# print the multiple table of a number n

'''n = int(input("Enter a number :"))
for i in range(1,11):
    print(n * i)'''


# pass statement which is null statement that does nothing . it is used as a placeholder for future code


'''for i in range(10):
   
    pass
print("here are worked :")
'''

# WAP to find the sum of first n numbers .(using while)

'''n =5
sum = 0
for i in range (1,n+1):
    sum +=i
    print(i)

print("Total sum of the numbers :",sum)
'''

# WAP to find the factorial of first n numbers.(using for)
# while
'''n = 5
fact = 1
i =1 
while i <= n:
    fact *=i
    i +=1
    print("Total number of factorial is..:",fact)
'''
# for 
'''n = 5
fact =1
for i in range(1, n+1):
    fact*=i
    print("Factorial",fact)

'''









































































