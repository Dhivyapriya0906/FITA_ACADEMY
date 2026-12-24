#Write a program to check the given password strong ot not using inbuilt func()
'''
password=input("Enter your password:")
check=True
upper=lower=digit=special=False
if(len(password)>=8 and len(password)<=16):
    i=0
    while(i<len(password)):
        if ('A'<=password[i]<='Z' ):
            upper=True
        elif ('a'<=password[i]<='z'):
            lower=True
        elif  ('1'<=password[i]<='9'):
            digit=True
        else:
            special=True
        i+=1
if(digit and special and lower and upper):
    print("Strong password!")
else:
    print("Not")
'''



#Number series
'''
1. take a last digit
2. perform respective logic operation
3. remove the last digit from the given number
4. update the latest numeber
'''

#WAP to print only special charcter in a string
'''
st=input("Enter str:")
i=0
while(i<len(st)):
    if ('A'<=st[i]<='Z'or 'a'<=st[i]<='z' or  '1'<=st[i]<='9' ):
        i+=1
        continue
    else:
        print(st[i],end=" ")
    i+=1
            
'''
#Vowel character from the string if the len(str) is even else print consonant
'''
st=input("Enter string:")
i=0
if(len(st)%2==0):
    print("Vowel Character:")
    while(i<len(st)):
        vow='aeiouAEIOU'
        if st[i]  in vow:
            print(st[i],end=" ")
        i+=1
else:
    print("Consonant character:")
    while(i<len(st)):
        vow ="aeiouAEIOU"
        if st[i] not in vow:
            print(st[i],end= " ")
        i+=1
'''
#wap to find and print the square of all integers in a heterogeneous list
'''
my_list = [10, 20, 30, 40, 50, 60, "Python", "Java", 75.5, True, 80, 90, "Hello", 100, False]
i=0
while(i<len(my_list)):
    if(type(my_list[i])==int):
        print("Square of ",my_list[i],": ",(my_list[i]**2))
    i+=1
'''
#WAP to find the factorial of the given number
'''
num=int(input("Enter num:"))
fact=1
=num
while(n>0):
    fact*=n
    n-=1
print("factorial of ",num," is " ,fact)

'''    
#WAP to count the no of digit in the given integer number
'''
num=int(input("Enter num:"))
count=0
n=num
while(n>0):
    count+=1
    n=n//10
print("Count of ",num," is ",count)
'''
#WAP to find sum of all even digit in and product of all odd digit in a given integer number
'''
num=int(input("Enter num:"))
prod_odd=1
sum_even=0
n=num
while(n>0):
    rem=n%10
    if(rem%2==0):
        sum_even+=rem
    else:
        prod_odd*=rem
    n=n//10
print("Sum of even digit: ",sum_even)
print("Prod of odd digit : ",prod_odd)
'''
#WAP to check the given number is palindrome or not
'''
num=int(input("Enter num:"))
rev=0
n=num
while(n>0):
    rem=n%10
    rev=rev*10+rem
    n=n//10
if(rev==num):
    print("Palindrome")
else:
    print("Not")
'''
#WAP to check whether the given num is armstrong number or not
'''
num=int(input("Enter num:"))
count=0
arm=0
n=num
while(n>0):
    count+=1
    n//=10
print("Count: ",count)
n=num
while(n>0):
    rem=n%10
    arm=arm+(rem**count)
    n=n//10
if(num==arm):
    print("Armstrong number ")
else:
    print("Not")

'''
#WAP to print all character in a string by using while loop
'''
st=input("Enter String: ")
i=0
while(i<len(st)):
    print(st[i],end=" ")
    i+=1
'''
#WAP to extract vowel and consonant in a given str
'''
st=input("Enter str:")
i=0
while(i<len(st)):
    vow='AEIOUaeiou'
    if st[i] in vow:
        print("Vowel is ",st[i])
    else:
        if('A'<=st[i]<='Z' or 'a'<=st[i]<='z'):
            print("Consonant is ",st[i])
    i+=1
'''



            
            
