def addition(a, b):
    return a + b

def square(n):
    return n * n

def is_even(n):
    return n % 2 == 0

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(addition(10, 20))
print(square(5))
print(is_even(8))
print(factorial(5))
