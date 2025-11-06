#SIMPLE PYTHON CALCULATOR 
print("slect operation to perform calculation")
print("1.ADDITION")
print("2.SUBSTRACTION")
print("3.MULTIPLICATION")
print("4.DIVISION")
operation=int(input("choose an operation: "))
result=0

if (operation in [1,2,3,4]):
    num_1=int(input("enter first number: "))
    num_2=int(input("enter second number: "))

    if (operation == 1):
        result=num_1+num_2
    elif (operation == 2):
        result=num_1-num_2
    elif (operation == 3):
        result=num_1*num_2
    elif (operation == 4):
        result=num_1/num_2    

else :
    print("invalid operation")    
         
print("the result is =",result)