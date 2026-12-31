#strings and conditon
first_str = "Avengers:"
second_str = "DoomsDay"
final_str = first_str + " " + second_str
print(final_str)
print("length of string is:",len(final_str))

# loop in sting with indexing
for i in range(len(final_str)):
    print(i," - " + final_str[i])

print(final_str[3:6])
print(final_str[-10:-1])
print(final_str.count("o"))
print(final_str.find("D"))
print(final_str.replace("Dooms","Happy"))