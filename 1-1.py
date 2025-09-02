#Reverse Vowels in a String
def reverse_vowels(s: str) -> str:
    s = list(s)
    vowels = "aeiouAEIOU"
    pt1 , pt2 = 0, len(s) - 1
    while pt1 < pt2:
        if s[pt1] not in vowels:
            pt1 += 1
            continue
        if s[pt2] not in vowels:
            pt2 -= 1
            continue
        s[pt1], s[pt2] = s[pt2], s[pt1]
        pt1 += 1
        pt2 -= 1
    return ''.join(s)

print(reverse_vowels("leetcode"))  # Output: "leotcede"