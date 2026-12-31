# dictionary in python 
# its a built in data type in pyhton that is used for storing data in key value pair

# Student ={
#     "name":"Bipesh Khadka",
#     "age": 21,
#     "faculty":"Engineering",
#     "program":"computer"
# }

# # accessing the value in dictionary
# print(Student)
# # using key
# print(Student['faculty'])
# # adding new value 
# Student["address"] = "Kohalpur, Banke"
# # new modified dictionary
# print(Student)


# nested dictionary practise
Personal_details = {
    "name":"Bipesh khadka",
    "marks":{
        "OOP":"98",
        "BigData":"99",
        "Machine learning":"97"
    },
    "faculty":"Engineering"
}
# printing and accessing values in nested dictionary

# print(Personal_details)
# print(Personal_details["marks"]["OOP"])
Personal_details["marks"]["Mathematics"]=100
# print(Personal_details)
# print(Personal_details["faculty"])
print(list[Personal_details.keys()])
print(Personal_details.values())
print(Personal_details.get("phone no"))

new_Data = {
    "first_name":"Bipesh",
    "second_name":"khadka",
    "address":"sukhad, kailali"
}

Personal_details.update(new_Data)
print(Personal_details)

# sets in Python 
# set is a collection of unique data which is mutable my itself but the element in a sets are immutable
# so the element of set can't be a list or a dictionary

# creating a set
mark = {67,90,99,70,90,100,99,67,"hari"} 
# to create empty set
result = set()
print(result)
print(mark)
print(len(mark))

# methods of sets
mark.add("shyam")
mark.remove(67)
# mark.pop()
name = {"hari","ram","gita","sita"}
print(mark.union(name))
print(mark.intersection(name))
mark.clear()
print(mark)
