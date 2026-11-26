# Filename: 04_Strings_Investigate_1.py
"""
Investigate Activity: String Methods

Run this code. Then, answer the questions below.
"""

messy_string = "   COSC 1010 is Awesome!   "

# Applying some string methods
stripped_string = messy_string.strip()
upper_case_string = messy_string.upper()
lower_case_string = messy_string.lower()
replaced_string = messy_string.replace("Awesome", "Great")

print(f"Original: '{messy_string}'")
print(f"Stripped: '{stripped_string}'")
print(f"Uppercase: '{upper_case_string}'")
print(f"Lowercase: '{lower_case_string}'")
print(f"Replaced: '{replaced_string}'")
print(f"Original after all methods: '{messy_string}'")


"""
Answer the following questions based on the output:

1. What does the `.strip()` method do? Where does it remove whitespace from?
   
The '.strip()' method removes the white space left behind by spaces, tabs, and newlines from both the left and right ends of a string but not the sections inbetween lines.

2. Does `.upper()` change the original `messy_string`? Why or why not?
   (Hint: Think about string immutability).

the '.upper()' method doesn't change the python strings due to the strings in python not being able to modified after their creation.
Instead '.upper()' returns a new string in uppercase leters while leaving the orignal alone


3. What are the arguments for the `.replace()` method? What does it do?

the arguments for the method are old which is the substring being targeted and new which replaces all instences of old with new

4. Can you chain methods together? Try to predict what the following line would print,
   and then uncomment it and run the code to check your prediction.
yes you can chain methods together. I predict that the next line will print cosc 1010 is awesome

"""
print(f"Chained: '{messy_string.strip().lower()}'")

