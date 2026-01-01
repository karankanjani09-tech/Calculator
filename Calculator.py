num_1 = int(input("enter first number: "))
num_2 = int(input("enter second number: "))
num_3 = input("enter character  '+'  '-'  '*'  '/' :   ")
if num_3 == "+":
    print("solution is ",num_1,num_3,num_2,"=",num_1 + num_2)
elif num_3 == "-" :
     print("solution is ",num_1,num_3,num_2,"=",num_1 - num_2)
elif num_3 == "*" :
      print("solution is ",num_1,num_3,num_2,"=",num_1 * num_2)
elif num_3 == "/" :
      print("solution is ",num_1,num_3,num_2,"=",num_1 / num_2)
else :
     print("invalid input")