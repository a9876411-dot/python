#build a number guessing game.generator a random number between 1 to 100 .give the user unlimited attempts .after each word guess say "too high"or "too low".count attempts and print them when the user wins:
import random 
number=random.randint(1,100)
attempts = 0
print("guess a number between 1 and 100")
while True:
   guess =int (input("enter the guess:"))
   attempts+=1
   if guess > number:
      print("too high!")
   elif guess < number:
      print("too low!")
   else:
    print("congratualtions! you guessed the number:")
    print(f"total attempts:{attempts}")
   
  