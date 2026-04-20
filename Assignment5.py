# Question1

# Python Program to count number of words in a sentence

# Prompt user to enter a sentence
Sentence = input("Enter a sentence: ")

# Split the sentence into words
Words = Sentence.split()

# Count number of words
Count = len(Words)

# Print the result
print(f"Number of words: {Count}")

# Question2

# Python Program to check if two words are anagrams

# Prompt user for two words
Word1 = input("Enter first word: ")
Word2 = input("Enter second word: ")

# Convert to lowercase and sort letters to ensure they each have the same letters
Word1_sorted = sorted(Word1.lower())
Word2_sorted = sorted(Word2.lower())

# Compare sorted words
if Word1_sorted == Word2_sorted:
    print("The words are anagrams")

else:
    print("The words are not anagrams")

# Question3

# Python Program to check if a string is a palindrome

# Prompt user to enter a string
Text = input("Enter a word or sentence: ")

# Convert to lowercase
Text = Text.lower()

# Reverse the string
Reversed_Text = Text[::-1]

# Check if original and reversed are the same
if Text == Reversed_Text:
    print("It is a palindrome")

else:
    print("It is not a palindrome")

# Question4

# Python Program to copy contents of one file to another

# Open the original file in read mode
File1 = open("file1.txt", "r")

# Read contents of the file
Content = File1.read()

# Close the first file
File1.close()

# Open new file in write mode
File2 = open("file2.txt", "w")

# Write copied content into new file
File2.write(Content)

# Close the new file
File2.close()

print("Content copied successfully")


# Question5

# Python Program to read and print each line of a file

# Open file in read mode
File = open("file1.txt", "r")

# Loop through each line in the file
for line in File:

    # Print each line
    print(line)

# Close the file
File.close()