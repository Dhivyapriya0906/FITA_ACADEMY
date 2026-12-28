#Prime and Fibonacci Generator
'''
print("\t1.Prime Number Generator. \n\t2.Fibonacci Generator")
what=int(input("Enter your option:"))
if(what==1):
    num=int(input("Enter number:"))
    i=1
    while(num>0):
        isprime=0
        for j in range(1,i+1):
            if(i%j==0):
               isprime +=1
        if isprime ==2:
            print(i,end=" ")
            num-=1
        i+=1
elif what == 2:
    num=int(input("Enter num:"))
    a=0
    b=1
    while(num>0):
        print(a,end=" ")
        a,b=b,a+b
        num-=1
else:
    print("Enter correct option")
'''
#Dictionaries and More on Dictionaries
'''
student={'name':"Dhivyapriya",'id':19,'Age':20,'Departement':"IT","CGPA":8.76}
print(student)
student["College"]="M.A.M CET"
student.pop("Age")
student["CGPA"]=9.00
print("\tAfter deletion and updation")
for key in student:
    print(key,":" ,student[key])
if "name" in student:
    print("Student name is exist")
else:
    print("Not exist")
    '''
#Create a Contact Book using Python dictionaries
'''
print("\t Welcome to Contact Book")
choice=0
dict={}
while(choice!=5):
    print("1. Add Contact\n2. Search Contact\n3. Delete Contact\n4. Display Contacts\n5. Exit")
    choice = int(input("Enter your choice:"))
    print("========================================================================================")
    if choice == 1:
        name=input("Enter name:")
        dict[name]=int(input("Enter ph.no:"))
        print("========================================================================================")

    elif choice == 2:
        value=input("Enter name:")
        if value in dict:
            print("Yes exist\n",dict[value])
        else:
            print("Not exist")
        print("========================================================================================")
    elif choice == 3:
        val=input("Enter contact wants to del:")
        if  val in dict:
            dict.pop(val)
        else:
            print("Contect doesn't exist")
        print("========================================================================================")

    elif choice == 4:
        for val in dict:
            print(val," : ",dict[val])
        print("========================================================================================")

    elif choice == 5:
        print("ThankYou!")
        break
    else:
        print("Enter correct option ")
        print("========================================================================================")
        '''
#Sets and Set Examples
'''
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))
'''
#Duplicate Remover and Common Friends Finder
'''
lis=[1,2,3,4,1,3,5,4,6,7,8,9]
se=set(lis)
re=list(se)
print(re)
print(se)
print("========================================================")
person1 = {"Arun", "Dhivya", "Daniel", "Priya"}
person2 = {"Dhivya", "Daniel", "Kumar", "Abi"}
print("Common Friends are:")
print(person1.intersection(person2))
'''
#Reading and Writing Text Files
'''
f=open("sample.txt",'w')
f.write("Hi I am Dhivyaaaa")
f.close()
f1=open("sample.txt","r")
print(f1.read())
f1.close()
f2=open("sample.txt","a")
f2.write("\nDhivya now Doing Python Fullstack at FITA Academy\nI am currently pursuing B.Tech in Information Technology\nI have strong interest in Java,Springboot,DSA")
f2.close()
f3=open("sample.txt",'r')
print(f3.readline())
print("================================")
print(f3.readlines())
f3.close()
'''
#Notes App
'''
print("Welcome to Notes")
check=True
while(check):
    print("1. Add Note\n2. View Notes\n3. Exit")
    choice =int(input("Enter choice:"))
    if choice == 1:
        f1=open("notes.txt","a")
        content=input("Enter you're content:")
        f1.write(content+"\n")
        f1.close()
    elif choice == 2:
        f2=open("notes.txt","r")
        for cont in f2.readlines():
            print(cont)
        f2.close()
    elif choice == 3:
        print("thank You ")
        break
    else:
        print("Enter correct option")
'''

#Binary Files and Pickle
'''
import pickle
dict={"Dhivya":7604938675,"Daniel":6379352474}
f=open("student.dat","wb")
pickle.dump(dict,f)
f.close()
with open("student.dat","rb") as f:
    data=pickle.load(f)
print(data)
'''
#Save and Load Contacts Using Pickle.
import os
import pickle
contact = {}

# Load existing contacts when program starts
if os.path.exists("contact.dat"):
    with open("contact.dat", "rb") as f:
        contact = pickle.load(f)

choice = 0
while(choice !=3):
    print("1. Save Contact\n2. Retrieve Contact\n3. Exit")
    choice=int(input("Enter your choice:"))
    print("===============================================")
    if choice == 1:
        name=input("Enter name: ")
        num=int(input("Enter number: "))
        contact[name]=num
        with open("contact.dat",'wb')as f:
            pickle.dump(contact,f)
        print("===============================================")

    elif choice == 2:
        with open ("contact.dat","rb") as f:
            data = pickle.load(f)
        print(data)
        print("===============================================")

    elif choice == 3:
        print("Thank You !")
        break
    else:
        print("Enter correct choice")
        print("===============================================")

        























































































































