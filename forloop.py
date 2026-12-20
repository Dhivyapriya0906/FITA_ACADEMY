'''
DAY 5
write a program  to print all  char in a string

string=input("Enter string:")
for i in string:
    print(i,end=" ")

Write a program to print only special char in string

st=input("Enter string:")
for char in st:
    if(char >='a' and char<='z' ) or (char >='A' and char<='Z'):
        pass
    elif(char>='0' and char<='9'):
        pass
    else:
        print(char)
print()

for char in st:
    if not ('A'<=char<='z' or 'a'<=char<='z' or '0'<=char<='9'):
        print(char,end=" ")

WAP to find and print square of all integers in heterogenous list



li=eval(input("Enter list:"))
print(li)
print(type(li))
for item in li:
    if(type(item)==int):
        print(item ** 2)
        
WAP to find the length of the string without using inbuit function

st=input("Enter input:")
length=0
for char in st:
    length+=1
print("Length of the ",st," is ",length)

5.	WAP to count number of odd and even number in a given homogenous list without using inbuilt function

li=eval(input("Enter list:"))
even_count=0
odd_count=0
for i in li:
    if(i%2==0):
        even_count+=1
    else:
        odd_count+=1
print("Odd count:",odd_count)
print("Even count:",even_count)

WAP to check wheether password is strong or not without using inbuilt

password=input("Enter Password:")
count=0
alpha_count=0
upp=0
num_check=0
special_num=0
for char in password:
    if ('a'<=char <='z'):
        alpha_count+=1
    elif('A'<=char<='Z'):
        upp+=1
    elif('0'<=char<='9'):
        num_check+=1
    else:
        special_num+=1
    count+=1 
if(alpha_count>=1 and upp>=1 and num_check>=1 and special_num >=1 and count>=8):
    print("Strong passsword!")
else:
    #print(count)
    print("Not")

        
'''
