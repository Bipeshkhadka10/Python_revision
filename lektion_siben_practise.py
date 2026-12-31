# writing a program to find or list the odd and even numbers in a file consisting of number seprated by commas

def check_num():
    with open("number.txt",'r') as f:
        data = f.read()
        list = data.split(',')
        even_list = []
        odd_list = []
        for i in list:
            num = int(i)
            print(num)
            if num%2 == 0:
                even_list.append(num)
            else:
                odd_list.append(num)
        print("Even list : ",even_list)
        print("Odd list : ",odd_list)

check_num()