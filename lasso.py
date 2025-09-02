# Generate a key for the free full version Bitsum Process Lasso Pro
import random
import string

def generate_key():
    characters = string.ascii_uppercase + string.digits
    key = ''.join(random.choice(characters) for _ in range(16))
    return key

free_key = generate_key()
print('Your free full version key for Bitsum Process Lasso Pro:', free_key)