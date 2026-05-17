'''a = 10
b = 20
sum = a + b
print(sum)



light ="red"
if( light =="green"):
    print("go")
elif(light == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")

str = input("Enter your age:")
print(type(str))


int("5")
val = float(input("Enter number :"))
print(type(val), val) 

int=("5")
val = float(input("Enter  some number :"))

print(type(val),val)'''
'''str1 = "shameen"
str2 = " sabir"

final_str = str1 + str2
print(final_str[0:8])
'''

'''marks = int(input("Enter your marks :"))

if(marks >= 90):
    grade = "A"
elif(marks >=85):
    grade = "B"
elif(marks  >= 75):
    grade="C"

else:
    grade= "D"
print("grade of the student :", grade)
'''
#nesting


'''age = 90

if(age >= 18):
    if(age >=80):
        print("cannot drive")
    else:
        print("can drive")            
else:
    print("cannot drive")        '''

# write a program if a number entered by the user is odd and even 


'''num = int(input("Enter a number :"))
if(num % 2 == 0):
    print("number is even ")
else:
    print("number is odd ")
'''


# write a program to find the greatest of 3 numbers entered by the user .

'''a = int(input("Enter first number :"))
b = int (input("Enter second number :"))
c = int(input("Enter third  number :"))
if(a >= b and a >= c):
    print("First number is largest",a)
elif(b >=c):
    print("second number is largeast ",b)
else:
    print("third is largest") '''


# write a program check if a number is a multiple of 7 or not

'''x = int(input("Enter a number :"))
if(x % 7 ==0):
    print("multiple of 7")
else:
    print("not a multiple")'''



a = int(input("enter first number :"))
b = int(input("enter second number :"))
c = int(input("enter third number :"))
d = int(input("enter fourth  number :"))
if(a >= b and a >= c  and a >= d):
    print("first is greater")
elif(b >= a and b>= c and b>= d):
    print("second is greater ")
elif(c >= a and c >= b and c >=d):
    print("third is greater ")
else:
    print("fourth is greater")            





