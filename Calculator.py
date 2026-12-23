a=float(input("Enter 1st No: "))
b=float(input("Enter 2nd No: "))
op=input("Choose + - * / : ")
if op =="+":
    print("Result= ", a+b)
elif op =="-":
    print("Result= ", a-b)
elif op =="*":
    print("Result= ", a*b)
elif op =="/":
    if b==0:
        print("cannot divide by zero")
    else:
        print("Result= ",a/b)
else:
    print("INVALID")