# This will cause the error:
print("=== ERROR EXAMPLE ===")
try:
    text = "hello"
    text[0] = "H"  # This causes: TypeError: 'str' object does not support item assignment
except TypeError as e:
    print(f"Error: {e}")

print("\n=== CORRECT WAYS TO MODIFY STRINGS ===")

# Method 1: Create a new string
text = "hello"
new_text = "H" + text[1:]  # Replace first character
print(f"Original: {text}")
print(f"Modified: {new_text}")

# Method 2: Use string methods
text = "hello"
new_text = text.replace("h", "H")  # Replace method
print(f"Using replace(): {new_text}")

# Method 3: Convert to list, modify, then join back
text = "hello"
char_list = list(text)
char_list[0] = "H"
new_text = "".join(char_list)
print(f"Using list conversion: {new_text}")

# Method 4: String slicing and concatenation
text = "hello"
new_text = "H" + text[1:]
print(f"Using slicing: {new_text}")

print("\n=== COMMON SCENARIOS WHERE THIS ERROR OCCURS ===")

# Scenario 1: Trying to modify characters in a loop
print("Scenario 1: Modifying string in loop")
text = "hello"
# WRONG:
# for i in range(len(text)):
#     text[i] = text[i].upper()  # This would cause the error

# RIGHT:
result = ""
for char in text:
    result += char.upper()
print(f"Correct result: {result}")

# Scenario 2: Trying to swap characters
print("\nScenario 2: Swapping characters")
text = "hello"
# WRONG:
# text[0], text[1] = text[1], text[0]  # This would cause the error

# RIGHT:
char_list = list(text)
char_list[0], char_list[1] = char_list[1], char_list[0]
result = "".join(char_list)
print(f"Swapped result: {result}")

# Scenario 3: Building strings
print("\nScenario 3: Building strings")
# WRONG approach (if you tried to modify existing string):
# result = "hello"
# result[0] = "H"

# RIGHT approaches:
# Option A: String concatenation
result = "H" + "ello"
print(f"Option A: {result}")

# Option B: String formatting
result = f"H{'ello'}"
print(f"Option B: {result}")

# Option C: join() method
result = "".join(["H", "e", "l", "l", "o"])
print(f"Option C: {result}")

print("\n=== REMEMBER ===")
print("Strings in Python are IMMUTABLE - you cannot modify them directly.")
print("Instead, create new strings using:")
print("- String methods (replace, upper, lower, etc.)")
print("- String concatenation (+)")
print("- String formatting (f-strings)")
print("- join() method")
print("- Convert to list, modify, then join back") 