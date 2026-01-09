#finding if the given number is a palindrome or not using while loop
number=int(input("Enter a positive number to check whether it is a palindrome or not:"))
temp=number
reverse=0

while temp>0:
    digit=temp%10
    reverse=reverse*10+digit
    temp//=10
    
if number==reverse:
        print(f"{number} is a palindrome number")
else:
        print(f"{number} is not a palindrome number")