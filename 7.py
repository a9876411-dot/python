# buld a student profile gererator ,take name,age ,grade (0,100)as a input print a formatted report card that include grde letter (A,B,C,D,F)pass/fail status and the one motivational line based on grade range:
name=str(input("enter the name of student:-"))
age=float(input("enter the age of student:-"))
print("enter only capital letter ")
grade=str(input("enter the grade of the student:-"))

if grade=='A':
    print("EXCELLENT: KEEP UP THE OUTSTANDING WORK:" )
elif grade=='B':
    print("GREAT JOB ! YOU're doing very well :")
elif grade=='c':
    print("good efforts!keep practcing and you'll improve:-")
elif grade=='D':
    print("don't give up ! focus on your weak areas and keep trying :")
elif grade=='F':
    print("you grade is your destiny keep learning and never stop trying. because a sheet of paper cannot decide your future:::: ")
else:
    print("invalid student grade")