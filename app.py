print("Hello Jhay, nice to have you")

#Assigment 1: String Practice

first_name = "John"
last_name = "Smith"

print (type(first_name))
print (type(last_name))

# Assignment 2: Integer Variable

age = 26

print (type(age))

# Assignment 3: Create A Sentence
greeting ='Good evening'
name = 'Bola'
age = 16

print(f"{greeting} {name} I am {age}")

# Assignment 4: Comments

state = 'lagos'
weight_in_lbs = 132.8
is_married = False

print(state)
print(weight_in_lbs)
print(is_married)

# Assignment 4: Fix Erro

print("Hello Bola") 
name = 'Bola'
age = 15

print(name)
print(type(age))

#Bonus challenge

name = 'John'
age = 14

print(f" Hello! My name is  {name} and I am {age} years old")

# Using the input key to insert 
name = input("What is your name: ")
print(f" Hello {name}")

birth_year = input('Enter your birth year: ')
age = 2027 - int(birth_year)
print(age)

first = float(input('First: '))
second = int(input('Second: '))
sum = first + second
print("Sum: " + str (sum))

weight = input("Weight: ")
unite = input("(K)g or (L)bs" )
if unite.upper == "K":
    converter = weight / 0.45
    print(f" weight in (L)bs: " + converter)
else:
     converter = int(weight) * 0.45
print(f" weight in (K)g: " + converter)







# Simple Calculator Program

# Ask user for input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Select operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter choice (1/2/3/4): ")

# Perform operation
if choice == '1':
    result = num1 + num2
    print("Result:", result)

elif choice == '2':
    result = num1 - num2
    print("Result:", result)

elif choice == '3':
    result = num1 * num2
    print("Result:", result)

elif choice == '4':
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        result = num1 / num2
        print("Result:", result)

else:
    print("Invalid choice!")


    # Percentage Calculator

# Get user input
number = float(input("Enter the number: "))
percentage = float(input("Enter the percentage: "))

# Calculate percentage
result = (percentage / 100) * number

# Display result
print("Result:", result)



has_keycard = True
knows_password = False
is_admin = False

if (has_keycard and knows_password) or is_admin:
    print("Access granted")
else:
    print("Access denied")


    has_items = True
payment_successful = False

if has_items and payment_successful:
    print("Checkout successful")
elif not has_items:
    print("Checkout failed: No items in cart")
elif not payment_successful:
    print("Checkout failed: Payment was not successful")

    #Fruits (exclude "Apple")

    fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

for fruit in fruits:
    if fruit != "Apple":
        print(fruit)

#2. Drinks (special message for Juice)


        drinks = ["Water", "Juice", "Soda", "Tea"]

for drink in drinks:
    if drink == "Juice":
        print("I love this drink!")
    else:
        print(drink)

  # 3. Print each letter on a new line
        word = "Amazing"

for letter in word:
    print(letter)

# 4. Skip the letter 'e'

    word = "Experience"

for letter in word:
    if letter == "e":
        continue
    print(letter)


# 
# 5. Numbers from 5 to 15
for i in range(5, 16):
    print(i)

# 6. Numbers divisible by 3 (1–30)
for i in range(1, 31):
    if i % 3 == 0:
        print(i)

# 7. Names longer than 4 characters

names = ["John", "Amanda", "Paul", "Catherine", "Mike"]

for name in names:
    if len(name) > 4:
        print(name)

#8. Count how many times 'o' appears

word = "Programming"

count = 0
for letter in word:
    if letter == "o":
        count += 1

print("Number of 'o':", count)


# 9. Numbers from 10 down to 1

for i in range(10, 0, -1):
    print(i)

# 10. Stop loop at the third item

items = ["Pen", "Book", "Bag", "Phone", "Shoes"]

for i in range(len(items)):
    if i == 2:  # third item (index starts at 0)
        break
    print(items[i])




greetings = "hello how are you!"

print(len(greeting))



birth_year = input('Enter your birth year: ')
birth_month = input('Enter birth_month: ')
age = 2027 - int(birth_year)
mm = 12 
print(age)




# 1. Create a list of 6 random numbers. Using a for loop with range(len()), print each number with
# its index. Then print only numbers greater than 10.


numbers = (12, 9, 15, 24, 30, 42 )

for x in range(len(numbers)):
  print (f"{x},{numbers}")




numbers = [12, 9, 15, 24, 30, 42]

# Print index and number
for index, num in enumerate(numbers):
    print(index, num)

# Print numbers greater than 10


for num in numbers:
    if num > 10:
        print(num)




# 1. Create a list of 6 random numbers. Using a for loop with range(len()), print each number with
# its index. Then print only numbers greater than 10.

    nums = [3, 15, 8, 22, 9, 12]

for i in range(len(nums)):
    print(i, nums[i])


for num in nums:
    if num > 10:
        print(num)

# 2. Using range(), generate numbers from 1 to 50. Print only numbers that are divisible by 4 but
# NOT divisible by 8.

for i in range(1, 51):
    if i % 4 == 0 and i % 8 != 0:
        print(i)


# 3. Given two lists: colors = ['blue', 'green', 'yellow'] and objects = ['car', 'house', 'shirt'], use a
# nested loop to combine them. Skip any combination where the color is 'green'.

colors = ['blue', 'green', 'yellow']
objects = ['car', 'house', 'shirt']

for color in colors:
    if color == 'green':
        continue
    for obj in objects:
        print(color, obj)

# 4. Using nested loops, print a pattern of stars (*) in a square shape of size 5x5. Then modify it
# to print only the diagonal stars.

for i in range(5):
    for j in range(5):
        print("*", end="")
    print()



for i in range(5):
    for j in range(5):
        if i == j:
            print("*", end="")
        else:
            print(" ", end="")
    print()



# 5 Given two lists: scores1 = [10, 20, 30] and scores2 = [5, 15, 25], use nested loops to print the
# sum of each pair. Then print only sums that are greater than 30

scores1 = [10, 20, 30]
scores2 = [5, 15, 25]

for a in scores1:
    for b in scores2:
        total = a + b
        print(total)

print("Sums greater than 30:")
for a in scores1:
    for b in scores2:
        total = a + b
        if total > 30:
            print(total)






            
# Password Strength Checker

password = input("Enter your password: ")

if len(password) >= 8:
    print("Strong password")
else:
    print("Weak password")












    # Number Guessing Game

import random

secret_number = random.randint(1, 10)

guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("Correct! You guessed the number.")
else:
    print("Wrong guess.")
    print("The correct number was:", secret_number)

# 1. Create a list of 5 fruits
fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]
print("Original list:", fruits)

# 2. Add a new fruit to the end
fruits.append("Pineapple")
print("After append:", fruits)

# 3. Insert a fruit at position 2
fruits.insert(2, "Cherry")
print("After insert:", fruits)

# 4. Remove the last item using pop()
fruits.pop()
print("After pop:", fruits)

# 5. Remove a specific fruit
fruits.remove("Banana")
print("After remove:", fruits)

# 6. Create and sort a list of numbers
numbers = [5, 2, 9, 1, 7]
numbers.sort()
print("Sorted numbers:", numbers)

# 7. Reverse the order of the list
numbers.reverse()
print("Reversed numbers:", numbers)

# 8. Count how many times a number appears
nums = [1, 2, 2, 3, 4, 2]
print("Count of 2:", nums.count(2))

# 9. Find the index of an element
print("Index of 3:", nums.index(3))

# 10. Combine two lists
list1 = ["A", "B", "C"]
list2 = [1, 2, 3]

combined_list = list1 + list2
print("Combined list:", combined_list)