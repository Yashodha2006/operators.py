# Simple program for addition and subtraction

# take inputs from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# perform operations
sum_result = num1 + num2
diff_result = num1 - num2
prod_result = num1 * num2
if num2 != 0:
    div_result = num1 / num2
else:
    div_result = None

# print results
print("Sum:", sum_result)
print("Difference (first − second):", diff_result)
print("Product:", prod_result)
if div_result is not None:
    print("Division (first ÷ second):", div_result)
else:
    print("Division: Error! Cannot divide by zero.")
