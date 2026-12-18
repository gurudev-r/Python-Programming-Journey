start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for number in range(start, end + 1):
    if number > 1:
        is_prime = True
        for divisor in range(2, number):
            if number % divisor == 0:
                is_prime = False
                break
        if is_prime:
            print(number, end=" ")
print()
