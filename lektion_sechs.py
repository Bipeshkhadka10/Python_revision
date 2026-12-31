

def show(items,n):
   
   if n == 0:
      print("empty")
      return
   else:
      print(items[n-1])
      show(items,n-1)

new_list =[1,3,5,6,4,2,2,4,6,7]

show(new_list,len(new_list))