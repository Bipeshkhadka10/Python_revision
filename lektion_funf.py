# loops in python i.e Basically of 2 types: while and for loops
# while loops
# print no 1-100
# list = []
# count = 1
# while count <= 100:
#     list.append(count)
#     count += 1
# print(count)
# print(list)

# 100-1
# while count >= 1:
#     list.pop() if len(list) != 0 else exit()
#     print(list)
#     count -= 1

# num = int(input("enter the no you want to search: "))
# tupp = (1,4,9,16,25,36,49,64,81,100)
# i = 0
# found = False
# while i < len(tupp):
#     found = True if tupp[i] == num  else False
#     if found == True:
#         print("number is found in ",i,"the index which is :", num)
#         break        
#     i += 1
# if not found:
#     print("number not found:")



# for loop
# vegetable = ["banana","cucumber","potatoes","tomato","chilly"]
# print("list of vegetables: ")
# for var in vegetable:
#     print(var)
# else:
#     print("finally list is made:")


# for loo with range()
# 1-100
# for num in range(1,100):
#     print(num)
# else:
#     print("finished")


#  with skip value 3
# for num in range(1,100,3):
#     print(num)
# else:
#     print("finished")

# # sum of n numbers
# n = int(input("enter the number u want to sum :"))
# sum = 0
# for num in range(1,n):
#     sum += num
# else:
#     print("the sum is : ",sum)


# finding factorial of n munber
num = int(input("enter the number whose factorial is to find: "))
fact = 1
for val in range(num, 1,-1):
    fact = val * fact     
print("The factorial of", num, "is:", fact)   



    