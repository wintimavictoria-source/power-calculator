# 1. Take inputs from the user
base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent (power): "))

# 2. Initialize the result variable to 1
result = 1

# 3. Use a for loop to multiply the base 'exponent' number of times
for i in range(exponent):
    result = result * base

# 4. Print the final result
print(f"{base} raised to the power of {exponent} is: {result}")