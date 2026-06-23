#write a program that takes a user's name ,age,and monthly salary as input ,calculate and print:- annual salary ,salary after 30% tax deducation and how many yeras  until then turn 60
name=str(input("enter the name:-"))
age=int(input("enter the age:-"))
monthlysalary=float(input("enter the monthly salary:-"))
#calculations:

annualsalary = monthlysalary*12
print(f"Annual Salary: {annualsalary}")
taxrate=int(input("enter the rate of tax:-"))
taxamount = annualsalary * (taxrate / 100)
print(f"Tax Amount: {taxamount}")
if age<60:
    years60 = 60 - age
    print(f"{name}, you have {years60} years until you turn 60.")
else:
    print("You are already 60 or above.")
