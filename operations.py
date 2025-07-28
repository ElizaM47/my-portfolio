num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
largest = max(num1, num2, num3)
print(f"The largest number is: {largest}")
smallest = min(num1, num2, num3)
print(f"The smallest number is: {smallest}")
if num1 == num2 == num3:
    print("All numbers are equal.")
elif num1 == num2 or num1 == num3 or num2 == num3:
    print("At least two numbers are equal.")
else:
    print("Not all numbers are equal.")
