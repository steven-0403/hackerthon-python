# Print numbers 1–20, but:
# "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both.

# Try writing it in one line using list comprehension or map/lambda!

print("FIZZBUZZ SOLUTIONS")
print("=" * 30)

# Solution 1: Traditional approach
print("\n1. Traditional approach:")
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# Solution 2: One-liner with list comprehension
print("\n2. One-liner with list comprehension:")
result = ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, 21)]
print(result)

# Solution 3: One-liner with map and lambda
print("\n3. One-liner with map and lambda:")
result = list(map(lambda i: "FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i), range(1, 21)))
print(result)

# Solution 4: More readable list comprehension (still one line)
print("\n4. More readable list comprehension:")
fizzbuzz = [
    "FizzBuzz" if n % 15 == 0 else 
    "Fizz" if n % 3 == 0 else 
    "Buzz" if n % 5 == 0 else 
    str(n) 
    for n in range(1, 21)
]
print(fizzbuzz)

# Solution 5: Using string concatenation trick
print("\n5. String concatenation trick:")
for i in range(1, 21):
    output = ""
    if i % 3 == 0:
        output += "Fizz"
    if i % 5 == 0:
        output += "Buzz"
    print(output or i)

# Solution 6: Ultra-compact one-liner
print("\n6. Ultra-compact one-liner:")
print([("Fizz"*(i%3==0)+"Buzz"*(i%5==0)) or str(i) for i in range(1,21)])

# Solution 7: Using dictionary lookup
print("\n7. Dictionary lookup approach:")
fizzbuzz_dict = {
    (True, True): "FizzBuzz",
    (True, False): "Fizz", 
    (False, True): "Buzz",
    (False, False): lambda x: str(x)
}
for i in range(1, 21):
    key = (i % 3 == 0, i % 5 == 0)
    result = fizzbuzz_dict[key]
    print(result(i) if callable(result) else result)

print("\n" + "=" * 30)
print("EXPLANATION:")
print("- % 15 == 0 checks for multiples of both 3 and 5")
print("- Ternary operators: condition ? true_value : false_value")
print("- List comprehension: [expression for item in iterable]")
print("- map(function, iterable) applies function to each item")
