import random,math
#Multiplication Table
'''num=int(input("Enter a number:"))
count=int(input("Enter how many count you want:"))
for i in range(1,count+1,1):
    print(num," x ",i," = ",(num*i))'''
#Number Guessing Game
'''number = random.randint(1, 100)
check=False
while(not check):
    n=int(input("Enter a number from 1 to 100 :"))
    if(number==n):
        print("You Guessed the Number !")
        check=True
    elif(number>n):
        print("The guess number is less than the number !")
    else:
        print("The guess number is greater than the number !")'''
            #Lists: Basics, More About Lists, Slicing
# Create a list of 5 integers and calculate the sum of all elements.
'''n=int(input("Enter how many ele wants to store:"))
lis=[]
summ=0
for i in range(n):
    val=int(input("Enter ele:"))
    lis.append(val)
for i in lis:
    summ+=i
print("Sum of List ele: ",summ)'''
#Find the largest number in a list without using max().
'''n=int(input("Enter how many ele wants to store:"))
lis=[]
maxx=float('-inf')
for i in range(n):
    val=int(input("Enter ele:"))
    lis.append(val)
for i in lis:
    if(maxx<i):
        maxx=i
print("Max of ",lis," is ",maxx)'''
#Count how many even and odd numbers are present in a list.
'''lis= [1, 2, 312, 42, 5, 6]
odd=0
even=0
for i in lis:
    if i % 2 == 0:
        even+=1
    else:
        odd+=1
print("Odd count:", odd)
print("Even count:",even)'''
#Remove duplicate elements from a list.
'''lis= [1, 2, 2, 3, 4, 4, 5]
upd_lis=[]
print("Before removing duplicate values")
print(lis)
for i in lis:
    if(i not in upd_lis):
        upd_lis.append(i)
print("After removing duplicate values")
print(upd_lis)'''
#Find the second-largest distinct element without using sort().
'''lis = [10, 20, 40, 30, 40]
maxx = float('-inf')
sec_maxx = float('-inf')
for i in lis:
    if(maxx < i):
        sec_maxx=maxx
        maxx=i
        
    elif ( sec_maxx<i and i!=maxx):
        sec_maxx=i
    print(i," : ",maxx,"  " ,sec_maxx)
print(lis)
print("Largest number :",maxx)
print("Second Largest number :",sec_maxx)'''
#Reverse a list without using the built-in reverse() method.
'''lis= [10, 20, 30, 40, 50]
length=len(lis)
upd_lis=[]
for i in range(length-1,-1,-1):
    upd_lis.append(lis[i])
print(upd_lis)'''
#Use slicing to extract every second element.
'''
lis=[10, 20, 30, 40, 50, 60]
upd_lis=[]

for i in range(0,len(lis)):
    if i%2==0 :
        upd_lis.append(lis[i])
print(upd_lis)
print(lis[::2])
'''
#Reverse a list using slicing only.
'''lis=[11,12,13,14,15]
print(lis[::-1])'''
#Extract the middle elements using slicing.
'''lis = [10, 20, 30, 40, 50, 60]

length = len(lis)
mid = length // 2

if length % 2 == 0:
    print("Middle elements:", lis[mid-1:mid+1])
else:
    print("Middle element:", lis[mid])

'''
#Rotate a list to the right by 2 positions using slicing
'''
arr= [1, 2, 3, 4, 5]
length=len(arr)-1
pos1=int(input("how many times you rotate:"))
pos=pos1%len(arr)
while(pos!=0):
    first = arr[length]
    for i in range(length, 0, -1):
        arr[i] = arr[i-1]
    arr[0] = first
    pos-=1
print(arr)

'''
#To-Do List in Memory (Add, Remove, View)
print("WELCOME TO TO DO LIST")
print()
lis=[]
ch=1
while(ch!=4):
    print("----------------------------------------------------------")
    print("1.Add a Task\n2.Remove Task\n3.View Task\n4.Exit")
    ch=int(input("Enter your Choice:"))
    print("----------------------------------------------------------")

    if(ch==1):
        print("Add your task one by one !")
        val=input()
        lis.append(val)
    elif(ch==2):
        for i in range(len(lis)):
            print(i,". ",lis[i])
        val=int(input("Which task you need to remove:?"))
        if(len(lis)<=val or len(lis)==0):
            print("Enter your correct choice !")
        else:
            lis.pop(val)
    elif ( ch==3):
        for i in range(len(lis)):
            print(i,". ",lis[i])
    elif(ch == 4):
        print("Thank you !")
        print("----------------------------------------------------------")

    else:
        print("Enter Valid number !")

        











