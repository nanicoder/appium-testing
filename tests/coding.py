#palindrome
test = "racecar"
# print(test == test[::-1])
result = ""
for char in test:
    result = char + result
print(palindrome := test == result)

#count dictionary
text = "hello world"
count_dict = {}
for char in text:
    # count_dict[char] = count_dict.get(char, 0) + 1
    if char in count_dict:
        count_dict[char] += 1
    else:
        count_dict[char] = 1
print(count_dict)

#duplicate
text = "hello world"
duplicates = set()
seen = set()
for char in text:
    if char in seen:
        duplicates.add(char)
    else:
        seen.add(char)
print(duplicates)

#track the biggest character count
text = "hello world"
count_dict = {}
for char in text:
    if char in count_dict:
        count_dict[char] += 1
    else:
        count_dict[char] = 1
max_char = max(count_dict, key=count_dict.get)
print(max_char, count_dict[max_char])

#track the biggest character count using max with a lambda
text = "hello world"
count_dict = {}
for char in text:
    if char in count_dict:
        count_dict[char] += 1
    else:
        count_dict[char] = 1
max_char = max(count_dict.items(), key=lambda x: x[1])
print(max_char[0], max_char[1])

#Track the biggest (largest and second largest)
nums = [4, 1, 7, 3, 9, 2]
largest = second_largest = None
for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest:
        second_largest = num
print(largest, second_largest)
