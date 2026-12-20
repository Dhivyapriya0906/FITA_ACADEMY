# write a program to check whether a gn number is valid indian mobile number or not without using inbuilt function such as len()

num=int(input("Enter Ph.no:"))
'''count=0
n=num
rem=num//1000000000
#print(rem)
if(rem>5 and rem<10):
    while(n>0):
        rem=n%10
        count+=1
        n//=10
#print("Count of digit in  um:",count)
if(count==10):
    print("Valid indian number")
else:
    print("Not")

if(rem>5 and rem<10):
    print("Valid indian number")
else:
    print("Not")'''


if(num>=6000000000 and num<=9999999999):
    print("Valid number")
else:
    print("Not")
