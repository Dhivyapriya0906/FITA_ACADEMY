#write a program to extract palindrome and non-palindrome from the homogeneous list
'''
lis=[122,4,424,56,565]
dict={}
for i in lis:
    rev=0
    n=i
    while(n>0):
        rem=n%10
        rev=rev*10+rem
        n//=10
    if(rev==i):
       dict[i]="Palindrome"
    else:
        dict[i]="not"
print(dict)
'''
#write a program to find length of list in hetrogeneous list extract in Dict. format
'''
lis=[122,4,424,56,565]
dict={}
for i in lis:
    count=0
    
    n=i
    while(n>0):
        n//=10
        count+=1
    dict[i]=count
print(dict)
'''
#write a program find and extract the factorial of first n natural number in dic format
'''
n=int(input("Enter n:"))
dict={}
for i in range(n+1):
    n=i
    fact=1
    while(n>0):
        fact=fact*n
        n-=1
    dict[i]=fact
print(dict)
'''
#write a program to sort a list in asending order
'''
arr = [5, 2, 8, 1, 3]

n = len(arr)

for i in range(n-1):
    for j in range(n-i-1):

        if arr[j] > arr[j+1]:
            temp = arr[j]
            arr[j] = arr[j+1]
            arr[j+1] = temp

print("Ascending order:", arr)
'''
#Program to print 1 to 100, which last digit of number is divisible by given n not a zero
n=int(input("Enter n:"))
if(n!=0):
    for i in range(11):
        last=i%10
        print("Last digit of ",i," is ",i%n)
































