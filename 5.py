#create a program that takes two numbers and a symbol (+,-,/,*,%)from the user and performs the correct operations . handle division by zero explicity with a customers error  messages,not a crash (to be done after day 3)
num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
symbol=(input("enter the operator:"))
if symbol=="+":
    print(f"the output is {num1+num2}")
elif symbol=="-":
    print(f"the output is {num1-num2}")  
elif symbol=="*":
    print(f"the output is {num1*num2}")
elif symbol=="/":
    if num2==0:
        print("caannot divide with zero")
    else:
     print(f"the output is:{num1/num2}")
elif symbol=="%":
    print(f"the output is:{num1%num2}")
else:
    print("invalid data")

