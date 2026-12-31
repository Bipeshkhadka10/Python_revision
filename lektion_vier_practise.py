# practise part of sets

items = set()
choice = input("Do you want to create set? y/n: ")
choice = choice.lower()
if choice in ("no", "n"):
    exit()
elif choice in ("yes","y"):
    Repete = True
    while(Repete):
        table = input("enter a piece of furniture: ")
        cat = input("write a comment on cat: ")
        items.add(table)
        items.add(cat)
        print(items)
        cycle = input("Do you want to add another in list: y/n")
        cycle = cycle.lower()
        Repete = True if cycle in ("yes","y") else False

# task to for the set
numClasses = None
subject_list = set()
choice = True
while(choice):
    subject = input("enter the subject: ")
    subject_list.add(subject)
    print(subject)
    print("Number of class required for student :",len(subject_list))
    decission = input("Want to add new subject ? y/n: ").lower()
    choice = True if decission in ("yes","y") else False


#  Dictionary final task 
result = {}

print("Dictionary is empty! add value " if len(result) == 0 else print(result))
cond = True
while(cond):
    subject = input("Enter the subject you want to add: ")
    value = float(input("Enter the mark of subject: "))
    result[subject] = value
    decission = input("Want to add new subject ? y/n: ").lower()
    cond = True if decission in ("yes","y") else False
print("Data Stored in Dictionary: \n",result)

