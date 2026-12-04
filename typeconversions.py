a=20
b=30.4
c= a+b 
print(c)
print("Type of a:", type(a))
print("Type of b:", type(b))
print("Type of c:", type(c))

#String to Integer

age= "25"
print("Type of age:", type(age))
age = int(age)
print("Type of age:", type(age))

#String to Float

salary= "50000.50"
print("Type of salary:", type(salary))
salary = float(salary)
print("Type of salary:", type(salary))

#Integer to String

marks= 90
print("Type of marks:", type(marks))    
marks = str(marks)
print("Type of marks:", type(marks))
print("Marks:", marks)

#Float to String

percentage= 90.5
print("Type of percentage:", type(percentage))
percentage=str(percentage)
print("Type of percentage",type(percentage))

#Boolean to String
is_student = True
print("Type of is_student:", type(is_student))
print("Is Student:", is_student)
is_student = str(is_student)
print("Type of is_student:", type(is_student))
print("Is Student:", is_student)

#String to Boolean
is_married = "False"
print("Type of is_married:", type(is_married))
is_married = bool(is_married)
print("Type of is_married:", type(is_married))

#Integer to Float

grade = 9
print("type of grade:",type(grade))
grade=float(grade)
print("type of grade:",type(grade))
print("Grade:",grade)

#Float to Integer

grade = 9.8
print("type of grade:",type(grade))
grade=int(grade)
print("type of grade:",type(grade))
print("grade:",grade)

#integer to Boolean

grade = 0
print("type of grade:",type(grade))
grade=bool(grade)
print("type of grade:",type(grade))
print("Grade:",grade)

#Boolean to Integer

is_student = False
print("type of is_student:",type(is_student))
is_student = int(is_student)
print("type of is_student:",type(is_student))
print("Is Student:", is_student)

#float to Boolean

percentage = 90.5
print("type of percentage:",type(percentage))
percentage=bool(percentage)
print("type of percentage:",type(percentage))
print("Percentage:",percentage)

#Boolean to Float

is_student = False
print("type of is_student:",type(is_student))
is_student = float(is_student)
print("type of is_student:",type(is_student))
print("Is Student:", is_student)


age =int(input("Enter your age: "))
print(type(age))