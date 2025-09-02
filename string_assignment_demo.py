print("STRING ASSIGNMENT METHODS")
print("=" * 40)

# Problem: This will cause TypeError
text = "hello"
print(f"Original string: '{text}'")

# This would cause an error:
# text[0] = 'H'  # TypeError: 'str' object does not support item assignment

print("\nSOLUTIONS:")

# Solution 1: Convert to list, modify, then join back
print("\n1. Convert to list, modify, then join:")
text = "hello"
text_list = list(text)  # Convert to list
text_list[0] = 'H'      # Modify the list
text = ''.join(text_list)  # Convert back to string
print(f"Result: '{text}'")

# Solution 2: String slicing and concatenation
print("\n2. String slicing and concatenation:")
text = "hello"
text = 'H' + text[1:]  # Take first char + rest of string
print(f"Result: '{text}'")

# Solution 3: Using string methods
print("\n3. Using string methods:")
text = "hello world"
text = text.replace('h', 'H')  # Replace characters
print(f"Result: '{text}'")

text = "hello world"
text = text.capitalize()  # Capitalize first letter
print(f"Capitalized: '{text}'")

text = "hello world"
text = text.title()  # Title case
print(f"Title case: '{text}'")

# Solution 4: Using f-strings or format
print("\n4. Using f-strings or format:")
text = "hello"
index = 0
new_char = 'H'
text = f"{new_char}{text[1:]}"
print(f"Result: '{text}'")

# Solution 5: For multiple character replacements
print("\n5. Multiple character replacements:")
text = "hello world"
replacements = {'h': 'H', 'w': 'W'}
for old, new in replacements.items():
    text = text.replace(old, new)
print(f"Result: '{text}'")

# Solution 6: Using list comprehension for complex modifications
print("\n6. List comprehension for complex modifications:")
text = "hello"
# Convert each character to uppercase if it's a vowel
text = ''.join([char.upper() if char in 'aeiou' else char for char in text])
print(f"Vowels uppercase: '{text}'")

# Solution 7: For array-like operations, use bytearray (mutable)
print("\n7. Using bytearray (mutable string-like object):")
text = "hello"
byte_text = bytearray(text, 'utf-8')  # Convert to mutable bytearray
byte_text[0] = ord('H')  # Assign using ASCII value
text = byte_text.decode('utf-8')  # Convert back to string
print(f"Result: '{text}'")

print("\nKEY POINTS:")
print("- Strings are IMMUTABLE in Python")
print("- You must create a NEW string, not modify the existing one")
print("- Use list() for complex character-by-character modifications")
print("- Use slicing + concatenation for simple modifications")
print("- Use string methods (.replace, .capitalize, etc.) when possible") 