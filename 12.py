#12. Print the following pattern using nested loops (n=5, take n as input):
#Then print the inverted version. Then the diamond. Three patterns, one program.

n = int(input("Enter the value of n: "))
print("\nNormal Triangle:")
for i in range(1, n+1):
    for j in range(1, i+1):
        print("*", end=" ")
    print()



    #inverted triangle
print("\n inverted triangle:")
for i in range(n , 0 , -1 ):
 for j in range(1, i+1):
    print("*", end=" ")
 print()


 #diamond triangle
print("/n diamond triangle")
for i in range(1,n+1):
   print(" " * (n-i), end="")       
   print("* " * i)  
for i in range(n-1,0,-1):
   print(" " * (n-i), end="")       
   print("* " * i)  
