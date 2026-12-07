#Check the number positive or negative
number = int(input("Enter a number: "))
if number > 0:
    print("The number is positive")
elif number < 0:
    print("The number is negative")
else:
    print("The number is zero")

#Check if a number is prime
number = int(input("Enter a number: "))
is_prime = True
if number > 1:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break
else:
    is_prime = False
if is_prime:
    print("The number is prime")
else:
    print("The number is not prime")

#Sum of digits of a number
number = int(input("Enter a number: "))
sum_of_digits = 0
while number > 0:
    digit = number % 10
    sum_of_digits += digit
    number //= 10
print("The sum of digits is", sum_of_digits)

#Check if a number is polindrome
number = int(input("Enter a number: "))
original_number = number
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10
if reverse == original_number:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")

#Multiplication table of a number
number = int(input("Enter a number: "))
for i in range(1, 11):
    print(number, "x", i, "=", number * i)

