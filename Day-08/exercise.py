# 💻 Exercises: Day 8

# Dictionary

# Create an empty dictionary called dog
dog = {}
print(dog)

# Add name, color, breed, legs, age to the dog dictionary
dog.update({
    "name": "Yash",
    "color": "White", 
    "breed": "Husky", 
    "legs": 4, 
    "age": 10})
print(dog)

# Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
Student = {
    "First_Name": "Gautam",
    "Last_Name": "Gupta",
    "Gender": "Male",
    "Age": 22,
    "Marital_Status": "Single",
    "Skills": ["Athlete", "Footballer", "BookWorm", "Ethusiast"],
    "Country": "India",
    "City": "Mumbai",
    "Address": "Room No.92, 1st Floor, Patel Building, G.K.Marg, Worli Naka."
}
print(Student)

# Get the length of the student dictionary
print(len(Student))

# Get the value of skills and check the data type, it should be a list
print(Student["Skills"], type(Student["Skills"]))

# Modify the skills values by adding one or two skills
Student["Skills"].extend(["Python","Data Analytics"])#use extend to add values in items, append to add values in list.
print(Student)

# Get the dictionary keys as a list
print(list(Student.keys()))

# Get the dictionary values as a list
print(list(Student.values()))

# Change the dictionary to a list of tuples using items() method
print(list(Student.items()))

# Delete one of the items in the dictionary
del Student["Marital_Status"]
print(Student)

# Delete one of the dictionaries
del dog
