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


