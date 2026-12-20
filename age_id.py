'''#wap to check whether a person is above age of 18 and has id card to attend the exam,if he doesn't have make him to move[Concept: Nested If]
age=int(input("Enter age:"))
id_card=(input("Enter if ,you have an id(y/n):"))
if(age>18):
    if(id_card=='y'):
        print("Welcome!")
    else:
        print("You have no id card !")
else:
    print("You're not eligible")'''
# wap to check the individual has 2+ years , if not ,they allocate has system admin,a person must completed internship,age>25,salary sli= development role
age=int(input("Enter age:"))
if(age>=25):
    exp=int(input("Enter experience:"))
    intern=input("completed the internship(y/n):")
    salary_slip=input('Have salary slip(y/n):')
    if(exp>2):
        if(intern=='y'):
            
            if(salary_slip=='y'):
                print("Development role!")
            else:
                print("You must have a salary slip,then may be consider for dev role")
        else:
            print("You must complete the internship,then may be consider for dev role")
    else:
         if(intern=='y'):
            if(salary_slip=='y'):
                print("System admin")
            else:
                print("You must have a salary slip,then may be consider for system admin role")
         else:
                print("You must complete the internship,then may be ci=onsider for admin role")
else:
    print("You are not eligible")
