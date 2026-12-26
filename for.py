#write a program to find and extract square of n natural numbers in Dictionary format
'''
n=int(input("Enter n:"))
dict={}
for i in range(n+1):
    dict[str(i)]=i**2
print(dict)
'''
#write a program to find sum of n natural numbers
'''
n=int(input("Enter n:"))
summ=0
for i in range(n+1):
    summ+=i
print("sum: ",summ)
'''
#write a program to print number from 1 to 100.
#print FIZZ if the number is divisible by 3
#or print buzz if number is divisible by 5
#or print fizzbuzz if divisible by both 3 and 5
#else print the number as it is.
'''
for i in range (1, 101):
    if(i % 3==0):
        print("FIZZ")
    elif(i% 5==0):
        print("BUZZ")
    elif(i %3==0 and i%5==0):
        print("FIZZBUZZ")
    else:
        print(i)
'''
