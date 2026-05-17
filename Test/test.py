# print("Hello Jhay, nice to have you")

# Assigment 1: String Practice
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