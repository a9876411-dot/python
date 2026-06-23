#Write a program that takes a list of numbers from the user (comma-separated input), then uses a while loop to keep removing the largest number until the list is empty, printing the list state after each removal.
num=list(map(int,input("enter number:").split(",")))
for i in range(len(num)):
    largest=max (num)
    num.remove(largest)
    print("After Removing",largest,":",num)


