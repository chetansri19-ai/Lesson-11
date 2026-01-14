# Ask the user to enter a number
num = int(input("Enter a number: "))

# Initialize digit count
count = 0

# Handle zero as a special case
if num == 0:
    count = 1
else:
    # Use while loop to count digits
    while num != 0:
        num = num // 10
        count += 1

# Display the result
print("Total number of digits:", count)
