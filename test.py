from collections import defaultdict

def group_anagrams(words):
    anagrams = defaultdict(list)
    for word in words:
        anagrams[''.join(sorted(word))].append(word)
    return list(anagrams.values())

# Example
print(group_anagrams(["listen", "silent", "enlist", "hello", "ohlle", "abc", "cab"]))
# Expected Output: [["listen", "silent", "enlist"], ["hello", "ohlle"], ["abc", "cab"]]