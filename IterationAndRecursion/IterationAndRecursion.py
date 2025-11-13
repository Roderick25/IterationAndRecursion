def factorial_iterative(n):
    """Calculates n! iteratively using for a loop."""
    if n < 0:
        return "Factorial is not defined for negative numbers"

    result = 1
    for i in range(2, n + 1):
        result *= i

    return result
num = 5
print(f"The iterative factorial of {num} is {factorial_iterative(num)}") 

print(f"5! = {factorial_iterative(5)}")
print(f"25! = {factorial_iterative(25)}")
print(f"50! = {factorial_iterative(50)}")
print(f"100! = {factorial_iterative(100)}")

def factorial_recursive(n):
    """Calculates n! recursively."""
    if n <= 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

num = 0
print(f"The recursive factorial of {num} is: {factorial_recursive(num)}")

print(f"5! = {factorial_recursive(5)}")
print(f"25! = {factorial_recursive(25)}")
print(f"50! = {factorial_recursive(50)}")
print(f"100! = {factorial_recursive(100)}")
