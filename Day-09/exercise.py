# 💻 Exercises: Day 9

# Exercises: Level 1

# Get user input using input(“Enter your age: ”). 
# If user is 18 or older, give feedback: You are old enough to drive. 
# If below 18 give feedback to wait for the missing amount of years. 

# Output:
# Enter your age: 30
# You are old enough to learn to drive.
# Output:
# Enter your age: 15
# You need 3 more years to learn to drive.
age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age entered.")
elif age >= 18:
    print("You are old enough to drive")
else:
    remaining_age = 18 - age
    year_word = "year" if remaining_age == 1 else "years"
    print(f"You need {remaining_age} more {year_word} to learn to drive.")

# Compare the values of my_age and your_age using if … else. 
# Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. 
# You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, 
# and a custom text if my_age = your_age. Output:

# Enter your age: 30
# You are 5 years older than me.
my_age = int(input("Enter your own age: "))
your_age = int(input("Enter his/her age: "))

if my_age < 0 or your_age < 0:
    print("Invalid age entered")
elif my_age == your_age:
    print("We are of same age")
elif my_age > your_age:
    diff = my_age - your_age
    year_word = "year" if diff == 1 else "years"
    print(f"I am {diff} {year_word} older than you.")
else:
    diff = your_age - my_age
    year_word = "year" if diff == 1 else "years"
    print(f"You are {diff} {year_word} older than me.")

# Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:

# Enter number one: 4
# Enter number two: 3
# 4 is greater than 3
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print(f"{num1} is greater than {num2}.")
elif num1 < num2:
    print(f"{num1} is smaller than {num2}.")
elif num1 == num2:
    print(f"Both {num1} & {num2} are same.")
    
# Exercises: Level 2
# Write a code which gives grade to students according to theirs scores:
# ```sh
# 90-100, A
# 80-89, B
# 70-79, C
# 60-69, D
# 0-59, F
# ```
marks = int(input("Enter your marks: "))

if marks < 0 and marks > 100:
    print(f"You entered invalid marks.")
elif marks >= 90 and marks <= 100:
    print(f"Congratulations. You got A Grade for scoring {marks} scores.")
elif marks >= 80 and marks < 90:
    print(f"Congratulations. You got B Grade for scoring {marks} scores.")
elif marks >= 70 and marks < 80:
    print(f"Congratulations. You got C Grade for scoring {marks} scores.")
elif marks >= 60 and marks < 70:
    print(f"Congratulations. You got D Grade for scoring {marks} scores.")
elif marks >= 0 and marks < 60:
    print(f"Congratulations. You got F Grade for scoring {marks} scores.")

# Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer
month = str(input("Enter the month: ")).strip().capitalize()

if month in ["January", 'February', "March"]:
    print("The season is Spring🌸.")
elif month in ["April", 'May', "June"]:
    print("The season is Summer🪭.")
elif month in ["July", 'August', "September"]:
    print("The season is Monsoon☔.")
elif month in ["October", 'November', "December"]:
    print("The season is Winter❄️.")
else:
    print("Invalid month entered.")

# The following list contains some fruits:
# ```sh
fruits = ['banana', 'orange', 'mango', 'lemon']
# ```

# If a fruit doesn't exist in the list, add the fruit to the list and print the modified list. 
# If the fruit exists print('That fruit already exist in the list')
guess = str(input("Enter the fruit: ")).strip().lower()

if guess in fruits:
    print(f"{guess} is already in the list")
elif guess not in fruits:
    fruits.append(guess)
    print(fruits) 

# Exercises: Level 3

# Here we have a person dictionary. Feel free to modify it!
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
        }
    }

# Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
if "skills" in person and person["skills"]:
    mid = len(person["skills"]) // 2
    print(f"Middle skill is {person['skills'][mid]}")
else:
    print("No skills available.")

# Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
if "skills" in person:
    if "Python" in person["skills"]:
        print("Yes. Python is there in list.")
    else:
        print("Python is not in skills.")
else:
    print("Skills key is not present in person dictionary")

# If a person skills has only JavaScript and React, print('He is a front end developer'), 
# if the person skills has Node, Python, MongoDB, print('He is a backend developer'), 
# if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), 
# else print('unknown title') - for more accurate results more conditions can be nested!
skills_set = set(person.get("skills", []))
if skills_set == {"JavaScript", "React"}:
    print("He is a front end developer")
elif {"Node", "Python", "MongoDB"}.issubset(skills_set):
    print("He is a backend developer")
elif {"React", "Node", "MongoDB"}.issubset(skills_set):
    print("He is a fullstack developer")
else:
    print("unknown title")

#  If the person is married and if he lives in Finland, print the information in the following format:
''' Asabeneh Yetayeh lives in Finland. He is married. '''
if person["is_married"] and person["country"] == "Finland":
    full_name = f"{person['first_name']} {person['last_name']}"
    print(f"{full_name} lives in {person['country']}. He is married.")