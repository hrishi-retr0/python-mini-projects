#get user input

num1_str = input("Enter the first number: ")
num2_str = input("Enter the second number: ")

#converting to float
num1 = float(num1_str)
num2 = float(num2_str)

#performing operations

addition = num1 + num2 
subtraction= num1 - num2
multipy = num1 * num2
division = num1/num2

#displaying results
print(f"Addition: {num1} + {num2} = {addition}")
print(f"Subtraction: {num1} - {num2} = {subtraction}")
print(f"Multiplication: {num1} * {num2} = {multipy}")
print(f"Division: {num1} / {num2} = {division}")
