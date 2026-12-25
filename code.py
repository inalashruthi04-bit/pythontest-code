#sum program 
#arthimatic operators

#a = int(input("Enter a: "))
#b = int(input("Enter b:  "))
#sum = a+b
#print("total: ", sum)

a = float(input("Enter the 1st num: "))
b = float(input("Enter the 2nd num: "))
op = input("Enter operator (+, -, *, /, %, **): ")

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
elif op == "%":
    print(a%b)
elif op == "**":
    print(a**b)
else:
    print("INVALID OPERATOR")    



#a = int(input("Enter a num:  "))

#if a > 0:
    #print("positive")
#elif a < 0:
    #print("negative")
#else:
    #print ("Zero")        





x = int(input("Enter a number:  "))

if x % 2 == 0:
    print("Num is Even ")

elif x % 2 != 0:
    print("Num is odd ")    

else:
    print("Invalid")      


#a = int(input("Enter a num:  "))

#if a > 0:
    #print("positive")
#elif a < 0:
    #print("negative")
#else:
    #print ("Zero")        



a = int(input("Enter age:  " ))

if a >= 18:
    print("Eligible to vote ")
elif a <= 18:
    print("Not Eligible")
else:
    print("Invalid Age") 

