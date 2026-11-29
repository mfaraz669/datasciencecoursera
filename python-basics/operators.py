number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
sum = number1 + number2
div = number1 / number2
mult = number1 * number2
sub = number1 - number2
floor_div = number1 // number2 # remove after decimal point
modules = number1 % number2 # remainder
exponent = number1 ** number2 # power


print("The sum of", number1, "and", number2, "is:", sum)
print("The division of", number1, "and", number2, "is:", div)
print("The multiplication of", number1, "and", number2, "is:", mult)
print("The subtraction of", number1, "and", number2, "is:", sub)
print("The floor division of", number1, "and", number2, "is:", floor_div)
print("The remainder of", number1, "and", number2, "is:", modules)
print("The exponent of", number1, "and", number2, "is:", exponent)

#logical operator
x= True
y = True
z = False

print(x and y) # True
print(x and z) # False
print(x or y) # True
print(x or z) # True
print(not x) # False -- reverse its value
print(not z) # True 
