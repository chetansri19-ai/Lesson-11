#Finding the sum of natural numbers using while loop

number1=int(input("Enter a positive number: "))
sum=0
i=1
while i<=number1:
    sum=sum+i
    i=i+1
print(f"the sum of the first {number1} natural numbers is :{sum}")
    