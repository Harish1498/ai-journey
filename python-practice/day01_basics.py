#Used of variables and print
name = 'Harish Soni'
age = 26
height = 5.9
is_learning = True

print(name,age)
print(type(age))
print(f"My name is {name} and {age} year old.")


# Functions : Function is a block of reusable code
def add(a,b):
    return a + b
result = add(3,8)
print(f"the sum of two value is {result}" )

# Defalut value in function 

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Harish"))
print(greet("Harish", "Namaste"))


# return multiple value in parament 
def min_max(numbers):
    return min(numbers), max(numbers)
data = [4, 9, 1, 7]
low, high = min_max(data)
print(low, high)
print(min(data))
print(max(data))
print(sum(data))


# List (How to used list)
fruits = ["Apple", "Banana", "Mango"]
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[-1])


fruits.append("Orange")
fruits.remove("Banana")

for fruit in fruits:
    print(fruit)

print(len(fruits))

# By using loop add list number without sum() function
five_number = [2,4,5,7,9]

total = 0

for fnum in five_number:
   total = total + fnum
print(total)


# Dictionary (Pair of key and values)

student = {"name":"Harish", "mark":90}

print(student["name"])
student["city"] = "Ajmer"
student["mark"] = "95"
del student["city"]
print(student.get("age",0))

for key, value in student.items():
    print(key,value)

# List comprehension

# nomral loop 

squares = []
for n in range(1, 6):
    squares.append(n*n)
print(squares)


# Comprehension
squares = [n*n for n in range(1, 6)]
print(squares)

# by using condition even number
even = [n for n in range(1, 11) if n % 2 == 0]
print(even)

squares = [n * n  for n in range(1,50) if n % 2 == 0 ]
print(squares)