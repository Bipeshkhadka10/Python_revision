#OOP in python programing 
# task1 wap a programming in oop to create or balance and name ,withdraw and show balance

class BankAccount:
    Owner = "anonymous"
    def __init__(self,Owner,Balance):
        self.Owner = Owner
        self.Balance = Balance

    def credi_Balance(self, credit):
        self.Balance += credit
        print(f"Dear Mr/Mrs.{self.Owner},{credit} is credited to your Bank Account.") 
                

    def withDraw_Balance(self, Amount):
        if Amount > self.Balance:
            print("Insufficient Balance.")
        else:
            self.Balance -= Amount
            print(f"Dear Mr/Mrs.{self.Owner}, {Amount} is withdraw from your Bank Account.") 
                    

    def display_Balance(self):
        print(f"Dear Mr/Mrs.{self.Owner} your bank balance is {self.Balance}") 


cus1 = BankAccount("Bipesh khadka",100000000000000000000000000000)
cus1.credi_Balance(5000000)
cus1.withDraw_Balance(10000)
cus1.display_Balance()

cus2 = BankAccount("",100020)
cus2.withDraw_Balance(5000)
cus2.display_Balance()




# task 2 write a program to take name and 3 subject marks and provide average using oop

class Student:
    def __init__(self,name,mark1,mark2,mark3):
        self.student_Name = name
        self.Mathematics = mark1
        self.Data_Science = mark2
        self.Machine_learning = mark3

    def display_result(self):
        average = (self.Mathematics + self.Data_Science + self.Machine_learning)/3
        print(f"Mr/Mrs {self.student_Name} your average marks is {average}")

stud1 = Student("Bipesh Khadka",99,98,100)
stud1.display_result()
        
