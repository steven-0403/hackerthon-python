"""Try solving this using both:

The | operator (Python 3.9+)

The update() method"""

def merge_dicts(a, b):
#    return a | b
    a.update(b)
    return a
    return a.update(b)

a = {'x': 1, 'y': 2}
b = {'y': 3, 'z': 4}
result = merge_dicts(a, b)
print(f"a = {a}")
print(f"b = {b}")
print(f"{{**a, **b}} = {result}") 