#Writing a program that decides if the given input is an armstrong number or not with while loop
number=int(input("Enter a positive number to check whether it is an armstrong number or not:"))
sum=0
temp=number
while temp>0:
    digit=temp%10
    sum+=digit**3
    temp//=10
if number==sum:
    print(f"{number} is an armstrong number")
else:
    print(f"{number} is not an armstrong number")