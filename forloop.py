#Sum of n number
'''
n=int(input("Enter n:"))
summ=0
for i in range(1,n+1):
    summ+=i
print("sum: ",summ)
'''
#Factorial
'''
n=int(input("Enter n:"))
fact=1
for i in range(1,n+1):
    fact*=i
print("sum: ",fact)
'''
#Reverse a string
'''
st=input("enter:")
print(st[::-1])
'''
#count vowels
'''
vow='aeiouAEIOU'
count=0
st=input('Enter:')
for char in st:
    if char in vow:
        count+=1
print(count)
'''
#Find maximum in list
'''
lis=[34,2,13,5,6,-67]
maxx=float('-inf')
for num in lis:
    if(maxx<num):
        maxx=num
print("Max: ",maxx)
'''
#sum of even numbers
'''
lis=[23,45,34,23,56,78]
summ=0
for num in lis:
    if(num%2==0):
        summ+=num

print("Sum of even number:", summ)
'''
#Palindrome
'''
num=12321
rev=0
n=num
while(n>0):
    rem=n%10
    rev=rev*10+rem
    n//=10
if(rev==num):
    print("Palindrome")
else:
    print("Not")
'''
#Fibonaci series
'''
a = 0
b = 1
n=int(input("Enter series:"))
for i in range(1,n):
    print(a,end=' ')
    a,b=b,a+b
    '''
#Multiplication of two complex numbers
'''
a = 2
b = 3

c = 4
d = 5

real = (a * c) - (b * d)
imaginary = (a * d) + (b * c)

print(real, "+", imaginary, "i")'''
#rotate array by k. Given an array rotate it to the right by k steps
'''
Input array = [1, 2, 3, 4, 5]                 |
k = 2                                         |
output :- 4, 5, 1, 2, 3                       |
-----------------------------------------------
lis=[1,2,3,4,5]
k=6
d=k%len(lis)
while(d>0):
    temp=lis[len(lis)-1]
    for i in range(len(lis)-1 , -1,-1):
        lis[i]=lis[i-1]
    lis[0]=temp
    d-=1
print(lis)
'''
#Longest word in a sentence
#given a sentence find the longest word in it
'''
Input :- "I love programming in python"
output :- programming

st=input("Enter :")
lis=st.split(' ')
count={}
maxx=0
maxx_word=''
for word in lis:
    count[word]=len(word)
    if(maxx<count[word]):
        maxx=count[word]
        maxx_word=word

print(maxx_word)

'''
#Intersection of two arrays
'''
Given two arrays find the common elements
array 1 = [1, 2, 3, 4]
array 2 = [3, 4, 5, 6]
output :- [3, 4]


lis=[1,2,3,4]
lis2=[3,4,5,6]
ans=[]
for num in lis:
    if num  in lis2:
        ans.append(num)
print(ans)
'''



















































