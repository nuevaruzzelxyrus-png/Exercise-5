# A program for you to calculate the length of a string.
a = "My name is Ruzzel Xyrus Nueva"
print(len(a))
# A program counts the number of characters in a string.
a = "from BSIT-1V in PTC"
print(len(a))
# A program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself.
word = "restart"
first_char = word[0]
modified_rest = word[1:].replace(first_char, '$')
final_result = first_char + modified_rest
print(final_result)
# A program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
str1 = 'abc'
str2 = 'xyz'
new_str1 = str2[:2] + str1[2:]
new_str2 = str1[:2] + str2[2:] 
result = new_str1 + " " + new_str2
print(result)
# Using + Concatenate Strings in Python using 4 variables concatenate them with spaces.
word1 = "Pateros" 
word2 = "Technological"
word3 = "College"
word4 = "Students"
sentence = word1 + " " + word2 + " " + word3 + " " + word4
print(sentence)
# Using + Concatenate Strings in Python get two strings from user input and concatenate them.
string1 = input("Enter first string: ")
string2 = input("Enter second string: ")
result = string1 + " " + string2
print("The concatenated result is:", result)
# Using + Concatenate in Python using your name and your age in a paragraph.
name = "Ruzzel"
age = 19
paragraph = "My name is " + name + " and I am " + str(age) + " years old."
print(paragraph)
