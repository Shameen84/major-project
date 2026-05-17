'''student = {
    "name" : "sjameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
    }
print(student["subjects"]["hidi"])'''
#myDict.key()return all keys
'''student = {
    "name" : "sjameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
    }
print(list(student.keys()))
print(len(student))'''



#myDict.values() returns all values

'''student = {
    "name" : "shameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
    }
print(student.values())'''

#myDict,items() return all kets , values pairs as tuples


'''student = {
    "name" : "shameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
    }

#print(list(student.items()))
pairs=list(student.items())
print(pairs[2])'''


#myDict() return the key according to values

'''student = {
    "name" : "shameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
}
print(student["name"])
print(student.get("name"))'''

#myDict.update(newdict) insert the specified items to the dictionary
'''student = {
    "name" : "shameen",
    "subjects" :{
        "phy": 99,
        "chem": 90,
        "hidi":100
        
        },
    "age": 19
}
student.update({"class":"BCA"})
print(student)
'''
#set in python
# set is the collection of the unordered items(index nhi hota like dictionary)
# each element in the set must be unique and immutable
# we cant store list and dictionary in a set because both are mutable
'''collection = {1,3,4,5,6,7,8,9,"hello"}
print(collection)
print(len(collection))
print(type(collection))'''
# it also store string value
# ignore the duplicate value
# if we want to create empty set using set()
#collection = {}
'''
print(type(collection))'''
'''collection = set()
print(type(collection))
 '''
#set methods

#set.add() adds element in set
'''collection ={1,2,3,4,5,6,7}
collection.add(9)
print(collection)'''


# set.remove()remove element in a set
'''collection ={1,2,3,4,5,6,7,8,9,10}
collection.remove(9)
print(collection)'''

#set.clear ()empties the set
'''collection ={1,2,3,4,5,6,7,8,9}
collection.clear()
print(collection)'''

#set.pop() removes a random values
'''collection = {1,2,3,4,5,6,7,8,9}
collection.pop()
print(collection)
'''

#it is a very important methods in a set
#set.union () combines both set value and return new

'''collection1 ={1,2,3,4}
collection2 ={4,5,6}
print(collection1.union(collection2))'''

#set.intersection () combines common values and return new


'''set1={1,2,3,4,5}
set2={2,3,4,5,6,7,8}
print(set1.intersection(set2))'''



#practices question 
 # store following word meaning in a python dictinoary
 # table :"a place of furniture ","list of facts and figure"
 # cat "a small animal" 
'''set = {
    "cat":" a small animal",
    "table" : ["a place of furniture","list of facts and figure"]
}
print(set)'''
# you are guven a list of sujects for students .Assume one classroom is required for 1 subject .How many classroom are needs by all studnts
'''set={
    "python", "C++","java","python","C","javascript","C++","java","C","javascript"
}
print(len(set))'''

# write a program to enter of 3 subjects from the user and store them in a dictionary . Start with an empty dictionary and add one by one .Use subject name as keys and makes as valu


'''marks={}
x = int(input("Enter phy:"))
marks.update({"phy": x})

r  = int(input("Enter chem:"))
marks.update({"chem": r})

x = int(input("Enter phy:"))
marks.update({"eng" : x})

print(marks)'''

# figure out a way to store 9 abd 9.0 as seprate values in the set. (you can take help of built_in data types)


values ={
    ("float",9.0),
    ("int",9)

}
print(type(values))












