#write a program that takes a string from the user and prints: total character ,total words , total vowels and string reversed -all using  f strings for output formattings
text=input("enter a string:")
print(f"text:{text}")

totalcharacters=len(text) 
print(f"total character:{totalcharacters}")

totalword=len(text.split())
print(f"total word:{totalword}")

vowels="aeiouAEIOU"
print(f"vowels:{vowels}")
totalvowels=0
for ch in text:
        if ch in vowels:
            totalvowels+=1
            print(f"total vowels:{totalvowels}")
print(f"string reversed:{text[:-1]}")
