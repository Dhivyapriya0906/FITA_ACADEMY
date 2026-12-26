#Find the total occurance of the character in the string
'''
st=input("Enter string:")
count={}
for char in st:
    if(char in count):
        count[char]+=1
    else:
        count[char]=1
print(count)
'''
#write a program to find sum of all even numbers and products of all odd numbers in a given homogeneous list    
'''
lis=[1,34,5,4,6,7,2,5,56,4,7]
even_sum=0
odd_sum=0
for i in lis:
    if(i % 2  == 0):
        even_sum+=i
    else:
        odd_sum*=i
print(even_sum)
print(odd_sum)
'''
#write a program to add all the integer value in a given list and print the final result
#then check whether the total value lies between 65 to 90 or not  if it is true print the result character
'''
st=[4,3,1,34,5,7,6,7]
summ=0
for i in st:
    summ+=i
if(65<=summ<=90):
    print(chr(summ))
else:
    print("Not")
'''
#write a program to add all the special symbols in a given input string
'''
st=input("Enter string:")
special=""
for i in st:
    if not ('a'<=i<='z' or '0'<=i<='9' or 'A'<=i<='Z'):
        special+=i
    else:
        continue
print(special)
'''
#write a program to extract the char  and change . if the character is upper change to lower, lower to upper, numbers to 0, and special character to *.
'''
st=input("enter string:")
for i in st:
    if('a'<=i<='z'):
        print(chr(ord(i)-32),end="")
    elif('A'<=i<='Z'):
        print(chr(ord(i)+32),end='')
    elif('0'<=i<='9'):
        print('0',end="")
    else:
        print("*",end='')
'''
#Find the total occurance of the given character in the string
'''
st = input("Enter string: ")
ch = input("Enter character to find: ")
count = 0
for char in st:
    if char == ch:
        count += 1
print(count)

'''



































