nums = [1, 2, 3, 4, 5]
first_largest= lowest_number = None
for num in nums:
    if first_largest is None or num > first_largest:
        first_largest = num
    if lowest_number is None or num < lowest_number:
        lowest_number = num

print("First largest:", first_largest)
print("Lowest number:", lowest_number)


# {
#     "name": "New York"
#     "country": "USA"
# }

#     response = requests.get("https://api.example.com/data")
#     print(response.json())
# va = response.json()
# print(va["name"])

# print the highest number and lowest number in a list

nums = [1, 2, 3, 4, 5]
highest_number = lowest_number = None
for num in nums:
    if highest_number is None or num > highest_number:
        highest_number = num
    if lowest_number is None or num < lowest_number:
        lowest_number = num

print("Highest number:", highest_number)
print("Lowest number:", lowest_number)

#parse the json
import json

json_data = '{"name": "New York", "country": "USA"}'
parsed_data = json.loads(json_data)
print("Name:", parsed_data["name"])
print("Country:", parsed_data["country"])

