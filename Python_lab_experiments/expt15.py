# Program to concatenate two strings and display a substring 
str1 = input("Enter first string: ")
str2 = input("Enter second string: ") 
# Concatenate the two strings 
result = str1 + str2 
print("Concatenated string:", result)
# Get starting and ending positions for substring 
start = int(input("Enter starting position: ")) 
end = int(input("Enter ending position: ")) 
# Extract and print substring 
substring = result[start:end] 
print("Substring:", substring) 
