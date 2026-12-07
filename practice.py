#Sum of numbers from 1 to 10
sum=0
for i in range(11):
    sum+=i
print(sum)

# Even numbers from 0 to 50

for i in range(51):
    if i%2==0:
        print(i)
    else:
        continue

#Multiplication 7 table
number = 7
for i in range(11):
    result = number * i
    print(number, "x" ,i, "=", result)

#Number from 10 to 1 in reverse order
num=10
while num>=1:
    print(num)
    num-=1