# basic revision of python from start to end
print("hello world this is my first code for python series \nThis is a part of second line \t and this is tab space")
# an employee data to be print
name = "Bishal gautam"
age = 24
is_skilled = True
Monthly_salary = 35500.67
Role = "supervisor at construciton"
bonus = 5000
Total_salary = None
print("Employee name:",name,"\n age:",age)
print("He is:",Role)
Total_salary = Monthly_salary + bonus
print("Total salary:",Total_salary)

''' Expression execution in python
there will be 4 example of this
'''

# example-1 string and numberical
A = '@'
B = 5
C = 2
E = '5'
print(A*(B+C))

#example-2 string and string
print(A+E)

#example-3 normal divide and integer division
print(B/C)
print(C//B) 

#example-4 if denominator is -ve and numerator is +ve output is -ve else +ve
print(B/(-4))

# inputs in python
'''
fullName = input("enter your full name:")
Age = int(input("enter age:"))
Marrige_status = bool(input("enter your marrige status:"))
print("my name is ",fullName,"i am ",Age,"years old")
result = "i am married" if Marrige_status == True  else "i am single"
print(result)
'''

# conditional statement
# check age group
if(age >=18 and age <= 60):
    print("you are adult")
elif(age>0 and age<=18):
    print("your are child")
elif(age>=60):
    print("your are old")
else:
    print("invalid age group")