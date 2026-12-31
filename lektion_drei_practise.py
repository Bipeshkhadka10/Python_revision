# #this is practise session for the list and tupples
# list = []

# for i in range(3):
#     movie_name = input(f"enter your {i + 1}st favourate movie name:")
#     list.append(movie_name)
# print("my favourate movie list:")
# for i in range(len(list)):
#     print(f"{i+1}.{list[i]}")


# # program to check palindrom contains in element
# elm_1 = [1,2,3,2,1]
# elm_2 = elm_1.copy()
# elm_2.reverse()
# print(elm_1)
# print(elm_2)
# for i in range(len(elm_1)):
#     if(elm_1[i]==elm_2[i]):
#         print("the element are palindrom")
#     else:
#         print("no palindrom found")



# tupple practise sessions with Z.B
tup = ('c','d','b','b','a','a','e','a')
print(f"total number of a grade:",tup.count('a'))


print(f"storing tupples value in list")
list = []
for i in range(len(tup)):
    list.append(tup[i])
print(type(list))
print(f"sorting list from A - D")
list.sort()
print(list)