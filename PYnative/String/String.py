# str = "JaSonAy"

# midIdx = int(len(str) / 2)
# ans = str[midIdx - 1:midIdx + 2]
# print(ans)

# str1 = "P@#yn26at^&i5ve"
# cntAlpha = 0
# cntDigit = 0
# cntSymbol = 0

# for char in str1:
#     if char.isalpha():
#         cntAlpha += 1

# print(cntAlpha)

# s1 = "Abcde"
# s2 = "Xyz"
# s3 = ""
# len1 = len(s1)
# len2 = len(s2)
# for i in range(min(len1, len2)):
#     s3 += s1[i] + s2[len2 - 1 - i]
# s3 += s1[min(len1, len2): len1]
# s3 += s2[0 : len2 - min(len1, len2)]
# print(s3)

# str1 = "Welcome to USA. usa awesome, isn't it?"
# str1 = str1.lower()
# print("The USA count is: ", str1.count("usa"))

# import re
# str1 = "PYnative29@#8496"
# digit_list = [int(num) for num in re.findall(r'\d', str1)]
# total = sum(digit_list)
# print(total)

# str1 = "abcd"
# print(''.join(reversed(str1)))

# str1 = "abcd"
# print(str1[::-1])

# str_list = ["Emma", "Jon", "", "Kelly", None, "Eric", ""]
# new_str_list = list(filter(None, str_list))
# print(new_str_list)

import re
str1 = '/*Jon is @developer & musician!!'
print("The original string is : ", str1)
result = re.sub(r'[^a-zA-Z\d\s]', '#', str1)
print(result)