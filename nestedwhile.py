#WAP to find plaindrome and non palindrome in a homogeneous list
'''
lis=["AmMa",'appa','thangai','thambibmahT']
n=len(lis)
i=0
while(i<n):
    rev=""
    j=len(lis[i])-1
    word=lis[i].lower()
    while(j>-1):
        rev+=word[j]
        j-=1
    if(rev==word):
        print("Palindrome!")
    else:
        print("Not")
    i+=1
    '''
#Print multiplication table from 1 to 3 upto 5
'''
i=1
while(i<=3):
    j=1
    while(j<=5):
        print(i," x ",j," = ",(i*j))
        j+=1    i+=1
    print()
'''
#print the pattern
#   *
#   * *
#   * * *
#   * * * *
'''
while(i<=4):
    print( '* '*i)
    i+=1
print()'''
#Method 2
'''
row=1
while(row<=4):
    col=1
    while(col<=row):
        print("*",end=" ")
        col+=1
    print()
    row+=1
'''

#print the number pattern
#   1
#   1 2
#   1 2 3
#   1 2 3 4
'''
row=1
while(row<=4):
    col=1
    while(col<=row):
        print(col,end=" ")
        col+=1
    print()
    row+=1
    '''
#print the pattern
#   * * * *
#   * * *
#   * *
#   *
'''
n=4
row=0
while(row<n):
    col=n
    while(col>row):
        print("*",end=" ")
        col-=1
    print()
    row+=1
'''
#   1
#   2 2
#   3 3 3
#   4 4 4 4                           
'''
n=4
row=1
while(row<=n):
    col=1
    while(col<=row):
        print(row,end=" ")
        col+=1
    print()
    row+=1
'''
#print the sq and cube of number from 1 to 5 using nested while loop
'''
n=1
while(n<=5):
    mul=2
    while(mul<=3):
        if(mul==2):
            print("SQUARE ",n,":",n**mul)
        if(mul==3):
            print("CUBE   ",n,":",n**mul)
        mul+=1
    print()
    n+=1
    '''
#Print prime number from 1 to 50
'''
i=2
while(i<=50):
    isprime=False
    j=2
    while(j<i):
        if(i%j==0):
            isprime=True
            break
        j+=1
    if(isprime):
        print(i ," is Composite number")
    else:
        print(i," is Prime number")
    i+=1
'''
#fly-ods triangle
#   1
#   2 3
#   4 5 6
#   7 8 9 10
'''
i=1
row=1
while(row<=4):
    col=1
    while(col<=row):
        print(i,end=" ")
        i+=1
        col+=1
    print()
    row+=1
'''
#print armstrong number from 1 to 10
'''
i=1
while(i<=10):
   
    count=0
    temp=i
    while(temp>0):
        count+=1
        temp//=10
    armstrong=0
    #print("count:",count)
    temp=i
    while(temp>0):
        rem=temp%10
        armstrong=armstrong+(rem**count)
        temp//=10
    if(armstrong==i):
        print("Armstrong number :",i)
    i+=1
'''
#     *
#       * *
#     * * *
#   * * * *

n=4
row=1
while(row<=n):
    if row == 1:
        print("  *")
        row+=1
        continue
    blank=n-row
    col=1
    while(col<=blank):
          print("",end="  ")
          col+=1
    col=n-row+1
    while(col<=n):
        print("*",end=" ")
        col+=1
    print()
    row+=1
        

































        
        
