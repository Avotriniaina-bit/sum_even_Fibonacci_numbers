def sum_even_fibonacci(limit):
    a, b = 0, 1
    total = 0

    while a <= limit:
        if a % 2 == 0:
            total += a
        a, b = b, a + b

    return total
n = int(input("Enter the limit: "))
result = sum_even_fibonacci(n)
print(result)