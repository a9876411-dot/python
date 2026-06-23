#write a program that prints all prime numbers between 1 and 500 using a for loop then rewrite it using a list comprehension in a single line both must produce indentical output:
print([n 
       for n in range(2, 501)
         if all(n % i != 0
                 for i in range(2, int(n**0.5) + 1))])