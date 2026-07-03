num1=float(input("Enter the number:"))
num2=float(input("Enter the number:"))

sum=num1+num2
difference=num1-num2
product=num1*num2
quotient = num1 / num2

print("addition:",sum)
print("subtration:",difference)
print("Multiplication:", product)
print("dividion:",quotient)

if num2!=0:
    quotient=num1/num2
    print("division:",quotient)
else:
    print("Error!division by zero is not allowed")