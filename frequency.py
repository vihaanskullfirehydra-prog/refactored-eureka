# Test dictionary
test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# Print the dictionary
print("Test Dictionary:", test_dict)

# Ask user for the value/key to check frequency
value = input("Enter the value you want to check frequency for: ")

# Print frequency
print("Frequency of", value, "is:", test_dict.get(value, 0))
