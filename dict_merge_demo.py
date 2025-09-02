print("DICTIONARY MERGING METHODS")
print("=" * 40)

# Sample dictionaries
a = {'x': 1, 'y': 2}
b = {'y': 3, 'z': 4}

print(f"Dictionary a: {a}")
print(f"Dictionary b: {b}")

# Method 1: Using ** operator (dictionary unpacking)
print("\n1. Using ** operator (dictionary unpacking):")
def merge_dicts(a, b):
    return {**a, **b}

result = merge_dicts(a, b)
print(f"{{**a, **b}} = {result}")
print("Note: b's values override a's values for duplicate keys")

# Method 2: Using dict() constructor with ** (only works if no duplicate keys)
print("\n2. Using dict() constructor:")
try:
    result2 = dict(**a, **b)
    print(f"dict(**a, **b) = {result2}")
except TypeError as e:
    print(f"dict(**a, **b) failed: {e}")
    print("This method doesn't work with duplicate keys")

# Method 3: Using | operator (Python 3.9+)
print("\n3. Using | operator (Python 3.9+):")
try:
    result3 = a | b
    print(f"a | b = {result3}")
except TypeError:
    print("| operator not available (Python < 3.9)")

# Method 4: Using update() method (modifies original)
print("\n4. Using update() method:")
a_copy = a.copy()  # Make a copy to avoid modifying original
a_copy.update(b)
print(f"a.update(b) = {a_copy}")
print("Note: This modifies the original dictionary")

# Method 5: Multiple dictionaries
print("\n5. Merging multiple dictionaries:")
c = {'z': 5, 'w': 6}
print(f"Dictionary c: {c}")
result_multiple = {**a, **b, **c}
print(f"{{**a, **b, **c}} = {result_multiple}")

# Method 6: Order matters!
print("\n6. Order matters (later values override earlier ones):")
result_ba = {**b, **a}  # b first, then a
print(f"{{**b, **a}} = {result_ba}")
print("Compare with {{**a, **b}} above - 'y' value is different!")

# Method 7: With additional key-value pairs
print("\n7. Adding extra key-value pairs:")
result_extra = {**a, **b, 'new_key': 'new_value'}
print(f"{{**a, **b, 'new_key': 'new_value'}} = {result_extra}")

# What ** does
print("\n" + "="*40)
print("WHAT ** DOES:")
print("="*40)
print("** is the 'dictionary unpacking' operator")
print("It 'unpacks' all key-value pairs from a dictionary")
print()
print("Example:")
print("a = {'x': 1, 'y': 2}")
print("{**a} is equivalent to {'x': 1, 'y': 2}")
print("{**a, **b} unpacks both dictionaries into a new one")
print()
print("Similar to * for lists/tuples:")
print("*[1, 2, 3] unpacks to 1, 2, 3")
print("**{'a': 1, 'b': 2} unpacks to a=1, b=2")

# Common use cases
print("\n" + "="*40)
print("COMMON USE CASES:")
print("="*40)

# Use case 1: Default values
print("\n1. Setting default values:")
defaults = {'timeout': 30, 'retries': 3}
user_config = {'timeout': 60}
final_config = {**defaults, **user_config}
print(f"defaults: {defaults}")
print(f"user_config: {user_config}")
print(f"final_config: {final_config}")

# Use case 2: Function arguments
print("\n2. Function with default arguments:")
def api_call(**kwargs):
    defaults = {'method': 'GET', 'timeout': 30}
    config = {**defaults, **kwargs}
    return f"API call with config: {config}"

result = api_call(url='https://api.example.com', method='POST')
print(result) 