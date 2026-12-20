#wap to check whether a given  input is alphabet ,digit,special symbol wihtout using inbuild function
num=input("Enter num:")
if((num>='a' and num<='z') or (num>='A' and num<='Z')):
    print("Alphabet")
elif(num>='0' and num<='9'):
    print("Number")
else:
    print("Special symbol")
