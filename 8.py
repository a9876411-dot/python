#write a program that accepts a sentence and a word from the user printL:how many times the word appers at what character position it first appers and the sentences with that wrod replaced by"***".
sentence=input("enter a sentence:")
word=input("enter a word to search:")
count=sentence.count(word)
position=sentence.find(word)
newsentence = sentence.replace(word,"***")

print (f"\n the word '{word}'appears{count}time(s)")
if position !=-1:
    print(f"first appears at character position:{newsentence}")
else:
    print("word not found in sentence:")
    print(f"sentence after  replacement :{newsentence}")