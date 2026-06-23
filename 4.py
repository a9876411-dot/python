#build a bmi calculator ,take height (cm) and weight(Kg) as input ,compute BMI ,and print the catagory (under weight/normal /overweight/onese) with a formatted health message:
def calculatebmi(weight,height):
    
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    return bmi

height=float(input("enter the height in cm:-"))
weight=float(input("enter the weight in kg:-"))
bmi =calculatebmi(weight,height)
if bmi<18:
    print("Health Message:our weight is below the range you follow the proper diet")
elif 18<= bmi<=24:
    print("Health Message :GREAT,your weight is under weight")
elif 24<= bmi<=29:
     print("Health Message:: Your weight is above the healthy range.")
else:
    print("Health message: your weight is much higher than the healthy range.")