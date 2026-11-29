age = int(input("Enter your age: "))
if age<13 and age>=0:
    print("You are a child.")
elif age<18 and age>=13:
    print("You are a teenager.")
else:
    print("You are an adult.")


#nested condition
num = int(input("Enter a number: "))
if num>0:
    print("The number is positive.")
    if num%2==0:
        print("The number is even.")
    else:
        print("The number is odd.")
else:
    print("The number is zero or negative.")