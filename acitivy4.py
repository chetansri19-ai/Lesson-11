#Writing a program to find the HCF (Highest Common Factor) of two numbers using while loop

number1=int(input("Enter the first positive number:"))
number2=int(input("Enter the second positive number:"))
a=number1
b=number2

while b!=0:
    temp=b
    b=a%b
    a=temp
    hcf=a
print(f"The Highest Common Factor of {number1} and {number2} is :{hcf}")