import pandas as pd
import numpy as np

# Create the Person table
person_data = {
    'personId': [1, 2],
    'lastName': ['Wang', 'Alice'],
    'firstName': ['Allen', 'Bob']
}
person_df = pd.DataFrame(person_data)

# Create the Address table
address_data = {
    'addressId': [1, 2],
    'personId': [2, 3],
    'city': ['New York City', 'Leetcode'],
    'state': ['New York', 'California']
}
address_df = pd.DataFrame(address_data)

print("Person table:")
print(person_df)
print("\nAddress table:")
print(address_df)

# Perform LEFT JOIN to get all persons and their addresses
# This is equivalent to: SELECT firstName, lastName, city, state 
# FROM Person LEFT JOIN Address ON Person.personId = Address.personId
result = person_df.merge(
    address_df[['personId', 'city', 'state']], 
    on='personId', 
    how='left'
)

# Select only the required columns in the correct order
final_result = result[['firstName', 'lastName', 'city', 'state']]

print("\nResult (LEFT JOIN):")
print(final_result)

# SQL equivalent:
# SELECT p.firstName, p.lastName, a.city, a.state
# FROM Person p
# LEFT JOIN Address a ON p.personId = a.personId

print("\n" + "="*50)
print("DEFAULTDICT DEMONSTRATION")
print("="*50)

from collections import defaultdict

# Example 1: defaultdict with list as default factory
print("\n1. defaultdict with list (grouping items):")
word_list = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_count = defaultdict(list)

for word in word_list:
    word_count[word].append(len(word))  # No KeyError!

print("Regular dict would raise KeyError, but defaultdict works:")
for word, lengths in word_count.items():
    print(f"{word}: {lengths}")

# Example 2: defaultdict with int as default factory (counting)
print("\n2. defaultdict with int (counting):")
letter_count = defaultdict(int)
text = "hello world"

for letter in text:
    if letter != ' ':  # Skip spaces
        letter_count[letter] += 1  # No need to check if key exists!

print("Letter counts:")
for letter, count in letter_count.items():
    print(f"'{letter}': {count}")

# Example 3: defaultdict with set as default factory
print("\n3. defaultdict with set (unique values):")
student_courses = defaultdict(set)
data = [
    ('Alice', 'Math'),
    ('Bob', 'Physics'),
    ('Alice', 'Physics'),
    ('Charlie', 'Math'),
    ('Alice', 'Chemistry')
]

for student, course in data:
    student_courses[student].add(course)  # Automatically creates set

print("Students and their courses:")
for student, courses in student_courses.items():
    print(f"{student}: {courses}")

# Example 4: defaultdict with lambda function
print("\n4. defaultdict with lambda (custom default):")
custom_default = defaultdict(lambda: "Not Found")
custom_default['existing'] = "Found"

print(f"custom_default['existing']: {custom_default['existing']}")
print(f"custom_default['missing']: {custom_default['missing']}")

# Example 5: defaultdict with nested structure
print("\n5. defaultdict with nested defaultdict:")
nested = defaultdict(lambda: defaultdict(list))

# Adding data
nested['fruits']['red'].append('apple')
nested['fruits']['red'].append('cherry')
nested['fruits']['yellow'].append('banana')
nested['vegetables']['green'].append('lettuce')

print("Nested defaultdict structure:")
for category, colors in nested.items():
    print(f"{category}:")
    for color, items in colors.items():
        print(f"  {color}: {items}")

# Comparison with regular dict
print("\n6. Comparison with regular dict:")
print("Regular dict approach (more verbose):")
regular_dict = {}
for word in word_list:
    if word not in regular_dict:
        regular_dict[word] = []
    regular_dict[word].append(len(word))

print("defaultdict approach (cleaner):")
default_dict = defaultdict(list)
for word in word_list:
    default_dict[word].append(len(word))  # Much cleaner!

print("Both give same result:")
print(f"Regular dict: {dict(regular_dict)}")
print(f"defaultdict: {dict(default_dict)}")