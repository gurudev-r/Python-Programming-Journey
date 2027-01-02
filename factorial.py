#excellent
def factorial(number):
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result


n = int(input("Enter a non-negative number: "))
if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial:", factorial(n))
