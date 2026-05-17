                      #list in python
'''marks = [90,86,75,87,65]
print(marks[3])
print(type(marks))
print(len(marks))
'''

'''student = ["shameen",99,"gonda"]
print(student[0])
student[0] = "alisha"
print(student)'''
#string are immutable(not changeable) in python

# list are mutable(changeable) in python


 #list slicing
'''marks =[33,44,23,56,64,90]
print(len(marks[-4:]))'''


  
    # list method
#list.append(4) add one element at the end[1,2,3,4]
#list.sort() sorts in ascending order[1,2,3]
#list.sort(reverse =True) sorts in descending order[3,2,1]
#list.reverse()reverse list
#list.insert(idex, el) insert element at index


'''list = [1,2,3,4,5,6]
list.append(4)
list.sort()
list.sort(reverse=True)
list.reverse()
list.insert(0,3)
print(list)'''

#list methods
#list.remove(1) reomoves first occurance of element
# list.pop(idx) removes elements at idx

'''list = [1,2,3,4,5,6,7,8]
list.remove(2)
print(list)'''

'''list = [1,2,3,4,5,6]
list.pop(0)
print(list)'''

                     # tuply in python
                     # it's immutable (not changleable)
                     

'''tup = (1,2,3,4,5,6,7)
print(tup[-1:])'''


           # tuple metods
'''tup = (1,2,3,4,5,5,5,5,5,5,5,5,5)
print(tup.count(5))'''


# write a program to ask the user to enter names of their 3 favorite movies and store them in a list



#solution:-

'''movies = []
mov = input("Enter 1st movie name:")
movies.append(mov)
mov = input("Enter 2nd movie name:")
movies.append(mov)
mov = input("Enter 3rd movie name:")
movies.append(mov)


print(movies)'''

# write a program if a list contains a palindrome of elements .(hinst :use copy() methods)
                          
#solution:-


'''list1 = [1,2,1]
#list2 = [1,2,3]


copy_list1 = list1.copy()
copy_list1.reverse()


if(copy_list1 == list1):
    print("palindrom")

    
else:
    print("not palindrome")'''
'''list1 = [1, 2, 1]

# Make a copy of list1
copy_list1 = list1.copy()

# Reverse the copied list
copy_list1.reverse()

# Check if the reversed list is equal to the original
if copy_list1 == list1:
    print("palindrome")
else:
    print("not palindrome")'''



'''tup = ("C","D","A","A","B","B","A")
print(tup.count("A"))'''

'''
tup = ["C","D","A","A","B","B","A"]
tup.sort()
print(tup)'''







# s=input("Enter what you want:")
# if s==s[::-1]:
#     print("palindrom")
# else:
#     print("not palindrom")    









