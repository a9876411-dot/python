#build a simple bill splitter ,take total bill amount,tax percentage ,tip percentage ,and number of people print each persons sharewith clean formatted output using f-string with 2 decimal precision


bill=int(input("enter the total bill:"))
tax=float(input("enter the amount of tax"))
tip=float(input("enter the amount of tip"))
people  =int(input("enter number of people:"))

total=bill+tax+tip

if people==0:
    print("number of people cannot be zer.")

else:
 perperson = total / people

print(f"total bill={total}")
print(f"each pereson pays ={perperson :.2f}")
