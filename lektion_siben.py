# Files I/O handling using python
# with open("practise.txt","w+") as f:
#     f.write("Hi everyone")


# f = open("practise.txt","a+")
# f.write("\n We are learning file i/p \n Using Python \n I love programming in Python")
# f.close()

# with open("practise.txt","r+") as f:
    # data = f.read(11)
    # data = f.read()
    # line1 = f.readline()
    # line2 = f.readline()
    # line3 = f.readline()
    # line4 = f.readline()
    # print(data)
    # print(line1)
    # print(line2)
    # print(line3)
    # print(line4)
    # df = data.replace("Python","JavaScript")
    # print(data.find("learning"))
    # print(data)
   


# taking a word from user and finding if it exist in the file or not

with open("demo.txt",'w') as f:
    f.write("Hi everyone\nMy name is Bipesh khadka.")
    f.write("\nI have been learning Pyhton since 3 days.")
    f.write("\nI find it quite intresting and easy language.")

# with open("demo.txt",'r') as f:
#     data = f.read()
#     print(data)


# checking the line when word is given by user.
def check_line(word):
    with open("demo.txt",'r') as f:
        check = True
        line_no = 1
        while check:
            data = f.readline()
            if not data:
                break            
            if word in data:
                print("word found in line : ",line_no)
                print("line : ",data)
                check = False
            line_no +=1
        if check:
            print("word not found in the data")
                        

word = input("Enter the word you want to check : ")
check_line(word)
